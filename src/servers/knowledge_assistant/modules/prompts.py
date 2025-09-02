# 💬 Prompts Module - MCP Prompt Templates for LLM Integration
# Provides reusable prompt templates for various knowledge tasks

from typing import List, Dict, Any, Optional
from fastmcp import FastMCP
from core import KnowledgeBase, PromptContext, Note

# ═══════════════════════════════════════════════════════════════
# 💬 PROMPT REGISTRATION
# ═══════════════════════════════════════════════════════════════

def register_prompts(server: FastMCP, kb: KnowledgeBase):
    """
    Register all prompt templates with the MCP server
    
    Prompts are templates that help LLMs understand how to process
    knowledge base content. They provide context and structure for
    generating responses.
    
    Architecture Note:
    Prompts should be modular and reusable. They define the "how"
    of LLM interaction while tools define the "what".
    
    Args:
        server: FastMCP server instance
        kb: KnowledgeBase instance
    """
    
    # ═══════════════════════════════════════════════════════════════
    # 📝 CONTENT GENERATION PROMPTS
    # ═══════════════════════════════════════════════════════════════
    
    @server.prompt("summarize-notes")
    async def summarize_notes_prompt(
        topic: str = "general",
        style: str = "balanced",
        length: str = "medium"
    ) -> List[Dict[str, str]]:
        """
        Generate a prompt for summarizing knowledge base notes
        
        Creates a structured prompt that helps LLMs create coherent
        summaries from multiple knowledge sources.
        
        Args:
            topic: Main topic to focus on
            style: Writing style (technical, simple, balanced)
            length: Output length (short, medium, long)
            
        Returns:
            Structured prompt messages for LLM
            
        Example:
            Used when generating topic summaries or overviews
        """
        
        # Search for relevant notes
        from ..core import SearchQuery
        query = SearchQuery(query=topic, limit=10)
        result = kb.search(query)
        
        # Build context from notes
        context_notes = []
        for note in result.notes[:5]:  # Use top 5 most relevant
            context_notes.append(f"""
**{note.title}** ({note.type})
Tags: {', '.join(note.tags)}

{note.content[:300]}...
""")
        
        notes_context = "\n---\n".join(context_notes)
        
        # Style-specific instructions
        style_instructions = {
            "technical": "Use precise terminology and include technical details",
            "simple": "Use clear, everyday language that anyone can understand",
            "balanced": "Balance technical accuracy with accessibility"
        }
        
        # Length instructions
        length_instructions = {
            "short": "Keep the summary concise (2-3 paragraphs)",
            "medium": "Provide a comprehensive summary (4-6 paragraphs)",
            "long": "Create a detailed analysis with examples (7+ paragraphs)"
        }
        
        return [
            {
                "role": "system",
                "content": f"""You are a knowledge synthesis expert. Your task is to create a coherent summary about '{topic}' based on the provided knowledge base content.

STYLE: {style_instructions.get(style, style_instructions['balanced'])}
LENGTH: {length_instructions.get(length, length_instructions['medium'])}

Guidelines:
- Synthesize information from multiple sources
- Maintain factual accuracy
- Identify key concepts and relationships
- Highlight any conflicting information
- Note gaps in knowledge where relevant
- Use clear section headers for organization"""
            },
            {
                "role": "user",
                "content": f"""Please create a summary about '{topic}' based on these knowledge base entries:

{notes_context}

Create a well-structured summary that synthesizes this information into a coherent overview."""
            }
        ]
    
    @server.prompt("generate-quiz")
    async def generate_quiz_prompt(
        topic: str,
        difficulty: str = "medium",
        question_count: int = 5
    ) -> List[Dict[str, str]]:
        """
        Generate a prompt for creating quiz questions
        
        Creates prompts that help LLMs generate educational quizzes
        based on knowledge base content.
        
        Args:
            topic: Topic for quiz questions
            difficulty: Question difficulty (easy, medium, hard)
            question_count: Number of questions to generate
            
        Returns:
            Prompt for quiz generation
        """
        
        # Get relevant knowledge
        from ..core import SearchQuery
        query = SearchQuery(query=topic, limit=8)
        result = kb.search(query)
        
        if not result.notes:
            return [
                {
                    "role": "system",
                    "content": "I don't have enough knowledge about this topic to create a quiz."
                }
            ]
        
        # Build knowledge context
        knowledge_content = []
        for note in result.notes:
            knowledge_content.append(f"""
### {note.title}
{note.content}
""")
        
        context = "\n".join(knowledge_content)
        
        difficulty_levels = {
            "easy": "Basic recall and understanding questions",
            "medium": "Application and analysis questions",
            "hard": "Synthesis and evaluation questions"
        }
        
        return [
            {
                "role": "system", 
                "content": f"""You are an educational content creator. Generate {question_count} quiz questions about '{topic}'.

DIFFICULTY: {difficulty_levels.get(difficulty, 'medium')}

Question Format:
- Mix multiple choice, true/false, and short answer
- Include clear, unambiguous questions
- Provide correct answers and explanations
- Base questions on the provided knowledge content
- Ensure questions test understanding, not just memorization

Output Format:
1. Question text
2. Options (if multiple choice)  
3. Correct Answer
4. Explanation

Make questions engaging and educationally valuable."""
            },
            {
                "role": "user",
                "content": f"""Create a quiz about '{topic}' based on this knowledge:

{context}

Generate {question_count} questions at {difficulty} difficulty level."""
            }
        ]
    
    @server.prompt("explain-concept")
    async def explain_concept_prompt(
        concept: str,
        audience: str = "general",
        use_analogies: bool = True
    ) -> List[Dict[str, str]]:
        """
        Generate a prompt for explaining complex concepts
        
        Creates prompts that help LLMs explain difficult concepts
        using knowledge base content and pedagogical techniques.
        
        Args:
            concept: Concept to explain
            audience: Target audience (general, technical, beginner)
            use_analogies: Whether to use analogies and examples
            
        Returns:
            Prompt for concept explanation
        """
        
        # Find relevant knowledge
        from ..core import SearchQuery
        query = SearchQuery(query=concept, limit=5)
        result = kb.search(query)
        
        # Build concept context
        concept_knowledge = []
        for note in result.notes:
            if any(concept.lower() in tag.lower() for tag in note.tags) or \
               concept.lower() in note.title.lower():
                concept_knowledge.append(f"""
**{note.title}**
{note.content}
""")
        
        knowledge_text = "\n\n".join(concept_knowledge) if concept_knowledge else "No specific knowledge found - use general explanation."
        
        audience_instructions = {
            "general": "Use accessible language for a general audience",
            "technical": "Use precise technical language for experts", 
            "beginner": "Use very simple language with lots of examples"
        }
        
        analogy_instruction = "Use analogies, metaphors, and real-world examples" if use_analogies else "Focus on direct, clear explanations"
        
        return [
            {
                "role": "system",
                "content": f"""You are an expert educator skilled at explaining complex concepts clearly.

AUDIENCE: {audience_instructions.get(audience, 'general audience')}
APPROACH: {analogy_instruction}

Explanation Structure:
1. Start with a simple definition
2. Break down into key components
3. Explain how parts work together
4. Provide practical examples
5. Address common misconceptions
6. Connect to related concepts

Make the explanation engaging and memorable."""
            },
            {
                "role": "user", 
                "content": f"""Please explain the concept of '{concept}' using this knowledge:

{knowledge_text}

Create a clear, engaging explanation suitable for {audience} audience."""
            }
        ]
    
    # ═══════════════════════════════════════════════════════════════
    # 🔍 ANALYSIS PROMPTS
    # ═══════════════════════════════════════════════════════════════
    
    @server.prompt("connect-ideas")
    async def connect_ideas_prompt(
        idea1: str,
        idea2: str,
        connection_type: str = "explore"
    ) -> List[Dict[str, str]]:
        """
        Generate a prompt for connecting different ideas
        
        Helps LLMs find and articulate relationships between
        different concepts in the knowledge base.
        
        Args:
            idea1: First idea or concept
            idea2: Second idea or concept  
            connection_type: Type of connection (compare, contrast, explore)
            
        Returns:
            Prompt for idea connection analysis
        """
        
        # Search for both ideas
        from ..core import SearchQuery
        
        result1 = kb.search(SearchQuery(query=idea1, limit=3))
        result2 = kb.search(SearchQuery(query=idea2, limit=3))
        
        # Build context for both ideas
        idea1_context = "\n".join([f"- {note.title}: {note.content[:200]}..." for note in result1.notes])
        idea2_context = "\n".join([f"- {note.title}: {note.content[:200]}..." for note in result2.notes])
        
        connection_instructions = {
            "compare": "Focus on similarities and common elements",
            "contrast": "Focus on differences and distinguishing features",
            "explore": "Explore all types of relationships and connections"
        }
        
        return [
            {
                "role": "system",
                "content": f"""You are a knowledge synthesis expert who excels at finding connections between ideas.

ANALYSIS TYPE: {connection_instructions.get(connection_type, 'explore all connections')}

Connection Analysis Framework:
1. Conceptual relationships
2. Practical applications
3. Historical connections
4. Causal relationships
5. Analogical similarities
6. Synergistic potential

Be specific and provide evidence for the connections you identify."""
            },
            {
                "role": "user",
                "content": f"""Analyze the connections between '{idea1}' and '{idea2}'.

Knowledge about '{idea1}':
{idea1_context}

Knowledge about '{idea2}':
{idea2_context}

Please {connection_type} the relationships between these concepts."""
            }
        ]
    
    @server.prompt("study-guide")
    async def study_guide_prompt(
        topic: str,
        focus_areas: List[str] = None,
        time_available: str = "medium"
    ) -> List[Dict[str, str]]:
        """
        Generate a prompt for creating study guides
        
        Creates comprehensive study guides based on knowledge base content.
        
        Args:
            topic: Main topic for study guide
            focus_areas: Specific areas to emphasize
            time_available: Study time (quick, medium, comprehensive)
            
        Returns:
            Prompt for study guide creation
        """
        
        # Get comprehensive knowledge about topic
        from ..core import SearchQuery
        query = SearchQuery(query=topic, limit=15)
        result = kb.search(query)
        
        # Organize knowledge by type
        organized_knowledge = {}
        for note in result.notes:
            note_type = note.type
            if note_type not in organized_knowledge:
                organized_knowledge[note_type] = []
            organized_knowledge[note_type].append(note)
        
        # Build structured context
        context = ""
        for note_type, notes in organized_knowledge.items():
            context += f"\n### {note_type.title()} Notes:\n"
            for note in notes:
                context += f"- **{note.title}**: {note.content[:150]}...\n"
        
        time_instructions = {
            "quick": "Create a condensed guide for quick review (key points only)",
            "medium": "Create a balanced guide with main concepts and details",
            "comprehensive": "Create a thorough guide with deep explanations"
        }
        
        focus_instruction = ""
        if focus_areas:
            focus_instruction = f"Pay special attention to: {', '.join(focus_areas)}"
        
        return [
            {
                "role": "system",
                "content": f"""You are an expert study guide creator who helps students learn effectively.

TIME SCOPE: {time_instructions.get(time_available, 'balanced approach')}
{focus_instruction}

Study Guide Structure:
1. Learning Objectives
2. Key Concepts Overview  
3. Detailed Content (organized logically)
4. Important Terms and Definitions
5. Practice Questions
6. Additional Resources
7. Study Tips

Make the guide practical and actionable for effective learning."""
            },
            {
                "role": "user",
                "content": f"""Create a study guide for '{topic}' based on this knowledge:

{context}

Focus on creating a practical learning resource that helps students understand and retain the material."""
            }
        ]
    
    @server.prompt("knowledge-gaps")
    async def knowledge_gaps_prompt(
        topic: str
    ) -> List[Dict[str, str]]:
        """
        Generate a prompt for identifying knowledge gaps
        
        Helps identify what's missing from the knowledge base
        on a particular topic.
        
        Args:
            topic: Topic to analyze for gaps
            
        Returns:
            Prompt for gap analysis
        """
        
        # Get current knowledge
        from ..core import SearchQuery
        query = SearchQuery(query=topic, limit=10)
        result = kb.search(query)
        
        current_knowledge = []
        covered_aspects = set()
        
        for note in result.notes:
            current_knowledge.append(f"- {note.title} ({note.type})")
            covered_aspects.update(note.tags)
        
        knowledge_summary = "\n".join(current_knowledge)
        aspects_covered = ", ".join(covered_aspects)
        
        return [
            {
                "role": "system",
                "content": f"""You are a knowledge audit specialist who identifies gaps in learning resources.

Gap Analysis Framework:
1. Fundamental concepts missing
2. Practical applications not covered
3. Advanced topics absent
4. Historical context gaps
5. Current trends/developments missing
6. Cross-connections to related fields
7. Different perspectives or viewpoints

Provide specific, actionable recommendations for filling gaps."""
            },
            {
                "role": "user",
                "content": f"""Analyze knowledge gaps for the topic '{topic}'.

Current Knowledge Base Coverage:
{knowledge_summary}

Aspects Currently Covered: {aspects_covered}

What important aspects, concepts, or perspectives are missing from this knowledge base about '{topic}'? Suggest specific additions that would make the knowledge more complete."""
            }
        ]
    
    print(f"💬 Registered {6} knowledge prompt templates")