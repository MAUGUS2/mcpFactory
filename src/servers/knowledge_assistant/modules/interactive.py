# 🔄 Interactive Module - Two-Way Communication Tools
# Implements conversational and interactive knowledge assistant features

from typing import Dict, Any, Optional, List
from fastmcp import FastMCP
from core import KnowledgeBase, SessionState, SearchQuery

# ═══════════════════════════════════════════════════════════════
# 🗂️ SESSION MANAGEMENT
# ═══════════════════════════════════════════════════════════════

# Global session storage - use Redis/database in production
sessions: Dict[str, SessionState] = {}

def get_session(user_id: str) -> SessionState:
    """
    Get or create user session
    
    Args:
        user_id: Unique user identifier
        
    Returns:
        User's session state
    """
    if user_id not in sessions:
        sessions[user_id] = SessionState(
            user_id=user_id,
            current_step="initial",
            context={},
            history=[]
        )
    
    return sessions[user_id]

def update_session(user_id: str, **updates) -> SessionState:
    """
    Update session data
    
    Args:
        user_id: User identifier
        **updates: Fields to update
        
    Returns:
        Updated session state
    """
    session = get_session(user_id)
    
    for key, value in updates.items():
        if hasattr(session, key):
            setattr(session, key, value)
        else:
            session.context[key] = value
    
    return session

# ═══════════════════════════════════════════════════════════════
# 🔄 INTERACTIVE TOOLS REGISTRATION
# ═══════════════════════════════════════════════════════════════

def register_interactive_tools(server: FastMCP, kb: KnowledgeBase):
    """
    Register interactive (two-way communication) tools
    
    These tools can ask questions back to users and maintain
    conversation state across multiple interactions.
    
    Architecture Note:
    Interactive tools use server.ask_user() to create bidirectional
    communication. They maintain state through sessions.
    
    Args:
        server: FastMCP server instance
        kb: KnowledgeBase instance
    """
    
    # ═══════════════════════════════════════════════════════════════
    # 🎓 GUIDED LEARNING TOOLS
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def guided_learning_session(
        user_id: str,
        topic: str = None,
        response: str = None
    ) -> str:
        """
        Start or continue a guided learning session about a topic
        
        This tool creates an interactive learning experience where the
        assistant asks questions to understand the user's knowledge level
        and learning goals, then provides personalized guidance.
        
        Args:
            user_id: Unique user identifier
            topic: Topic to learn about (optional on first call)
            response: User's response to previous question (optional)
            
        Returns:
            Next question or learning content
            
        Example Flow:
            1. Call: guided_learning_session(user_id="student1")
            2. Assistant asks: "What would you like to learn about?"
            3. Call: guided_learning_session(user_id="student1", response="machine learning")
            4. Assistant asks: "What's your current level with machine learning?"
            5. Continue conversation...
        """
        session = get_session(user_id)
        
        # Add to conversation history
        if response:
            session.history.append({
                "role": "user",
                "content": response,
                "timestamp": str(__import__('datetime').datetime.now())
            })
        
        # Initial interaction - ask what to learn
        if session.current_step == "initial":
            if topic:
                session.context["topic"] = topic
                session.current_step = "assess_level"
                return server.ask_user(user_id, f"Great! I'd love to help you learn about {topic}. What's your current experience level? (beginner/intermediate/advanced)")
            else:
                session.current_step = "get_topic"
                return server.ask_user(user_id, "Hello! I'm your knowledge assistant. What topic would you like to explore together?")
        
        # Get topic if not provided initially
        elif session.current_step == "get_topic":
            if response:
                session.context["topic"] = response
                session.current_step = "assess_level"
                
                # Check if we have knowledge about this topic
                query = SearchQuery(query=response, limit=5)
                result = kb.search(query)
                
                if result.notes:
                    return server.ask_user(user_id, f"Perfect! I have {len(result.notes)} knowledge items about {response}. What's your current experience level with this topic? (beginner/intermediate/advanced)")
                else:
                    return server.ask_user(user_id, f"I'd love to help with {response}, though I have limited knowledge about it in my database. What specific aspect interests you most?")
        
        # Assess user's knowledge level
        elif session.current_step == "assess_level":
            if response:
                session.context["level"] = response.lower()
                session.current_step = "learning_goals"
                
                level_responses = {
                    "beginner": "Great! We'll start with the fundamentals.",
                    "intermediate": "Excellent! We can dive into more detailed concepts.",
                    "advanced": "Perfect! We can explore advanced topics and connections."
                }
                
                level_msg = level_responses.get(response.lower(), "Thanks for letting me know your level.")
                return server.ask_user(user_id, f"{level_msg} What would you like to achieve? (understand basics/deep dive/practical application/exam prep)")
        
        # Understand learning goals
        elif session.current_step == "learning_goals":
            if response:
                session.context["goal"] = response
                session.current_step = "create_plan"
                
                # Generate personalized study plan
                topic = session.context.get("topic", "general")
                level = session.context.get("level", "intermediate")
                
                # Search for relevant knowledge
                query = SearchQuery(query=topic, limit=10)
                result = kb.search(query)
                
                if result.notes:
                    # Create learning path based on level and goal
                    plan_items = []
                    for i, note in enumerate(result.notes[:5]):
                        plan_items.append(f"{i+1}. {note.title} ({note.type})")
                    
                    plan_text = "\n".join(plan_items)
                    session.context["study_plan"] = plan_items
                    session.current_step = "start_learning"
                    
                    return server.ask_user(user_id, f"""I've created a personalized learning path for you:

{plan_text}

This is tailored for {level} level with focus on {response}. Would you like to:
A) Start with item 1
B) Jump to a specific item
C) Modify the plan
D) Get more details about any item

What's your choice?""")
                else:
                    return "I don't have enough knowledge about this topic to create a detailed plan. Would you like to add some knowledge first, or should we explore a different topic?"
        
        # Execute learning plan
        elif session.current_step == "start_learning":
            if response:
                choice = response.upper().strip()
                
                if choice.startswith("A") or "start" in response.lower():
                    # Start with first item
                    plan_items = session.context.get("study_plan", [])
                    if plan_items:
                        session.context["current_item"] = 0
                        session.current_step = "learning"
                        
                        # Get first note details
                        topic = session.context.get("topic")
                        query = SearchQuery(query=topic, limit=1)
                        result = kb.search(query)
                        
                        if result.notes:
                            note = result.notes[0]
                            return server.ask_user(user_id, f"""Let's start with: {note.title}

{note.content}

Do you understand this concept? Ask me any questions, or say 'next' to continue to the next item.""")
                
                elif choice.startswith("B"):
                    return server.ask_user(user_id, "Which item number would you like to start with? (1-5)")
                
                elif choice.startswith("C"):
                    return server.ask_user(user_id, "What would you like to modify about the learning plan?")
                
                elif choice.startswith("D"):
                    return server.ask_user(user_id, "Which item would you like more details about? (give me the number or name)")
        
        # Active learning conversation
        elif session.current_step == "learning":
            if response:
                if "next" in response.lower():
                    current_item = session.context.get("current_item", 0)
                    plan_items = session.context.get("study_plan", [])
                    
                    if current_item + 1 < len(plan_items):
                        session.context["current_item"] = current_item + 1
                        # next_item = plan_items[current_item + 1]  # Not used
                        
                        # Get next note
                        topic = session.context.get("topic")
                        query = SearchQuery(query=topic, limit=10)
                        result = kb.search(query)
                        
                        if len(result.notes) > current_item + 1:
                            note = result.notes[current_item + 1]
                            return server.ask_user(user_id, f"""Next: {note.title}

{note.content}

Any questions about this? Or say 'next' to continue.""")
                    else:
                        session.current_step = "completed"
                        return server.ask_user(user_id, "Congratulations! You've completed the learning plan. Would you like to:\nA) Review what we covered\nB) Take a quiz\nC) Explore related topics\nD) Start a new topic")
                
                else:
                    # User has a question - provide detailed answer
                    topic = session.context.get("topic")
                    
                    # Search for relevant information
                    query = SearchQuery(query=f"{topic} {response}", limit=3)
                    result = kb.search(query)
                    
                    if result.notes:
                        answer = f"Great question! Based on my knowledge:\n\n"
                        for note in result.notes[:2]:
                            answer += f"From '{note.title}': {note.content[:200]}...\n\n"
                        answer += "Does this help answer your question? Any follow-up questions, or shall we continue with 'next'?"
                    else:
                        answer = "That's an interesting question! I don't have specific information about that in my knowledge base. Would you like to add this as a note for future reference, or shall we continue with the current topic?"
                    
                    return server.ask_user(user_id, answer)
        
        # Session completed
        elif session.current_step == "completed":
            if response:
                choice = response.upper().strip()
                
                if choice.startswith("A"):
                    # Review session
                    topic = session.context.get("topic")
                    plan_items = session.context.get("study_plan", [])
                    review = f"We covered {topic} with these items:\n"
                    review += "\n".join(f"✓ {item}" for item in plan_items)
                    return server.ask_user(user_id, f"{review}\n\nWould you like to start a new learning session?")
                
                elif choice.startswith("B"):
                    # Take quiz
                    return server.ask_user(user_id, "I'll create a quiz for you! How many questions would you like? (3-10)")
                
                elif choice.startswith("C"):
                    # Explore related topics
                    topic = session.context.get("topic")
                    query = SearchQuery(query=topic, limit=10)
                    result = kb.search(query)
                    
                    related_tags = set()
                    for note in result.notes:
                        related_tags.update(note.tags)
                    
                    if related_tags:
                        return server.ask_user(user_id, f"Related topics you might enjoy: {', '.join(list(related_tags)[:5])}. Which one interests you?")
                
                elif choice.startswith("D"):
                    # Start new topic
                    session.current_step = "initial"
                    session.context.clear()
                    return server.ask_user(user_id, "What new topic would you like to explore?")
        
        return "I'm not sure how to help with that. Would you like to start a new learning session?"
    
    @server.tool()
    async def knowledge_interview(
        user_id: str,
        domain: str = None,
        response: str = None
    ) -> str:
        """
        Conduct an interactive interview to assess knowledge gaps
        
        This tool interviews the user to understand what they know
        and don't know about a domain, then suggests learning paths.
        
        Args:
            user_id: User identifier
            domain: Knowledge domain to assess
            response: User's response to interview question
            
        Returns:
            Next interview question or assessment results
        """
        session = get_session(user_id)
        
        # Initialize interview
        if session.current_step == "initial":
            if domain:
                session.context["domain"] = domain
                session.context["known_items"] = []
                session.context["unknown_items"] = []
                session.context["question_count"] = 0
                session.current_step = "interviewing"
                
                # Get first knowledge item to ask about
                query = SearchQuery(query=domain, limit=10)
                result = kb.search(query)
                
                if result.notes:
                    session.context["available_notes"] = [note.id for note in result.notes]
                    first_note = result.notes[0]
                    return server.ask_user(user_id, f"Let's assess your knowledge of {domain}. Do you know about: {first_note.title}? (yes/no/somewhat)")
                else:
                    return f"I don't have knowledge items about {domain} to interview you about. Would you like to choose a different domain?"
            else:
                return server.ask_user(user_id, "I'll interview you to assess your knowledge gaps. What domain should we focus on?")
        
        elif session.current_step == "interviewing":
            if response:
                # Process response
                response_lower = response.lower()
                question_count = session.context.get("question_count", 0)
                available_notes = session.context.get("available_notes", [])
                
                # Record knowledge level
                current_note_id = available_notes[question_count] if question_count < len(available_notes) else None
                
                if current_note_id:
                    if "yes" in response_lower:
                        session.context["known_items"].append(current_note_id)
                    elif "no" in response_lower:
                        session.context["unknown_items"].append(current_note_id)
                    else:  # "somewhat"
                        session.context.setdefault("partial_items", []).append(current_note_id)
                
                # Move to next question
                session.context["question_count"] = question_count + 1
                next_question_idx = question_count + 1
                
                # Continue interview or finish
                if next_question_idx < len(available_notes) and next_question_idx < 5:  # Max 5 questions
                    next_note = kb.get_note(available_notes[next_question_idx])
                    if next_note:
                        return server.ask_user(user_id, f"Do you know about: {next_note.title}? (yes/no/somewhat)")
                
                # Interview complete - provide assessment
                session.current_step = "assessment"
                
                known_count = len(session.context.get("known_items", []))
                unknown_count = len(session.context.get("unknown_items", []))
                partial_count = len(session.context.get("partial_items", []))
                total_asked = known_count + unknown_count + partial_count
                
                if total_asked == 0:
                    return "Interview completed, but I couldn't assess your knowledge properly. Would you like to try again?"
                
                knowledge_percentage = (known_count + partial_count * 0.5) / total_asked * 100
                
                assessment = f"""Knowledge Assessment Results for {session.context.get('domain', 'this domain')}:

✅ Known: {known_count} topics ({known_count/total_asked*100:.0f}%)
❓ Partial: {partial_count} topics ({partial_count/total_asked*100:.0f}%)
❌ Unknown: {unknown_count} topics ({unknown_count/total_asked*100:.0f}%)

Overall Knowledge Level: {knowledge_percentage:.0f}%"""
                
                if unknown_count > 0:
                    assessment += f"\n\nRecommendation: Focus on the {unknown_count} unknown topics first."
                
                return server.ask_user(user_id, f"{assessment}\n\nWould you like me to:\nA) Create a study plan for unknown topics\nB) Test you on topics you marked as 'known'\nC) Interview you on a different domain")
        
        elif session.current_step == "assessment":
            if response:
                choice = response.upper().strip()
                
                if choice.startswith("A"):
                    # Create study plan for unknown topics
                    unknown_items = session.context.get("unknown_items", [])
                    if unknown_items:
                        study_plan = []
                        for note_id in unknown_items:
                            note = kb.get_note(note_id)
                            if note:
                                study_plan.append(f"• {note.title}")
                        
                        plan_text = "\n".join(study_plan)
                        return server.ask_user(user_id, f"Study Plan for Unknown Topics:\n{plan_text}\n\nStart learning with the first item?")
                    else:
                        return server.ask_user(user_id, "Great! You seem to know most topics. Would you like to interview on a more advanced domain?")
                
                elif choice.startswith("B"):
                    return server.ask_user(user_id, "Testing feature coming soon! Would you like to try a different option?")
                
                elif choice.startswith("C"):
                    # Reset for new domain
                    session.current_step = "initial"
                    session.context.clear()
                    return server.ask_user(user_id, "What new domain would you like me to interview you about?")
        
        return "I'm not sure how to continue the interview. Would you like to start over?"
    
    @server.tool()
    async def clarification_helper(
        user_id: str,
        query: str,
        response: str = None
    ) -> str:
        """
        Help users refine unclear or ambiguous queries
        
        When users ask vague questions, this tool helps clarify
        what they're really looking for through guided questions.
        
        Args:
            user_id: User identifier
            query: User's original query
            response: User's response to clarification question
            
        Returns:
            Clarification question or refined search results
        """
        session = get_session(user_id)
        
        # Store original query
        if "original_query" not in session.context:
            session.context["original_query"] = query
        
        # Initial clarification
        if session.current_step == "initial":
            # Try to identify ambiguity in the query
            ambiguous_terms = []
            
            # Check for vague terms
            vague_indicators = ["it", "this", "that", "stuff", "things", "something", "anything"]
            for term in vague_indicators:
                if term in query.lower():
                    ambiguous_terms.append(term)
            
            # Check for multiple possible interpretations
            search_query = SearchQuery(query=query, limit=15)
            result = kb.search(query)
            
            if not result.notes:
                session.current_step = "no_results"
                return server.ask_user(user_id, f"I couldn't find any information about '{query}'. Could you rephrase this or provide more specific terms?")
            
            # Analyze result diversity to detect ambiguity
            note_types = set(note.type for note in result.notes)
            all_tags = set()
            for note in result.notes:
                all_tags.update(note.tags)
            
            if len(note_types) > 2 or len(all_tags) > 8:
                # Query seems ambiguous
                session.current_step = "clarifying"
                
                # Group results by type
                by_type = {}
                for note in result.notes[:6]:
                    if note.type not in by_type:
                        by_type[note.type] = []
                    by_type[note.type].append(note.title)
                
                clarification = f"I found {len(result.notes)} results for '{query}', but they cover different areas:\n\n"
                
                for note_type, titles in by_type.items():
                    clarification += f"**{note_type.title()}**: {', '.join(titles[:3])}\n"
                
                clarification += f"\nWhich area interests you most? Or would you like me to show results from a specific category?"
                
                return server.ask_user(user_id, clarification)
            
            else:
                # Query is clear enough
                return f"Found {len(result.notes)} clear results for '{query}'. The search seems specific enough!"
        
        elif session.current_step == "clarifying":
            if response:
                # User provided clarification
                refined_query = f"{session.context['original_query']} {response}"
                
                # Search with refined query
                search_query = SearchQuery(query=refined_query, limit=10)
                result = kb.search(search_query)
                
                if result.notes:
                    refined_results = []
                    for note in result.notes[:5]:
                        refined_results.append(f"• **{note.title}** - {note.content[:100]}...")
                    
                    results_text = "\n".join(refined_results)
                    session.current_step = "completed"
                    
                    return server.ask_user(user_id, f"Great! Here are refined results:\n\n{results_text}\n\nWould you like more details about any of these, or shall I search for something else?")
                else:
                    return server.ask_user(user_id, "I still couldn't find specific results. Could you try a different approach or more keywords?")
        
        elif session.current_step == "no_results":
            if response:
                # Try new search with user's rephrased query
                search_query = SearchQuery(query=response, limit=10)
                result = kb.search(search_query)
                
                if result.notes:
                    session.current_step = "completed"
                    return f"Perfect! Found {len(result.notes)} results for your rephrased query: '{response}'"
                else:
                    return server.ask_user(user_id, "Still no results. Would you like to:\nA) Try different keywords\nB) Add this topic to the knowledge base\nC) Explore related topics")
        
        return "Let me help you clarify your question. What specifically are you looking for?"
    
    print(f"🔄 Registered {3} interactive (two-way) tools")