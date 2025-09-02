# 🎲 Sampling Module - Real MCP Sampling with FastMCP 2.0
# Demonstrates real LLM sampling through client using ctx.sample()

from typing import Dict, Any, List
from fastmcp import FastMCP, Context
from core import KnowledgeBase, SearchQuery

# ═══════════════════════════════════════════════════════════════
# 🎲 REAL SAMPLING TOOLS WITH FASTMCP 2.0
# ═══════════════════════════════════════════════════════════════

def register_sampling(server: FastMCP, kb: KnowledgeBase):
    """
    Register sampling tools using FastMCP 2.0 real sampling capabilities
    
    These tools demonstrate how to use ctx.sample() to request LLM
    completions from the client, enabling sophisticated AI workflows
    where the server can leverage the client's LLM for text generation.
    
    FastMCP 2.0 Key Features:
    - ctx.sample() for real LLM sampling requests
    - Client-side LLM execution (security & privacy)
    - Advanced model preferences and parameters
    - Human-in-the-loop design for trust & safety
    
    Args:
        server: FastMCP 2.0 server instance
        kb: KnowledgeBase instance
    """
    
    # ═══════════════════════════════════════════════════════════════
    # 📚 KNOWLEDGE-FOCUSED SAMPLING TOOLS
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def generate_factual_summary(
        topic: str,
        max_length: str = "medium",
        ctx: Context = None
    ) -> Dict[str, Any]:
        """
        Generate factual summary using real LLM sampling
        
        Uses the client's LLM to create accurate, well-structured summaries
        of knowledge base content about a specific topic.
        
        Args:
            topic: Topic to summarize
            max_length: Summary length (short=200, medium=400, long=800 words)
            ctx: FastMCP context for sampling
            
        Returns:
            Generated summary with metadata
            
        Example:
            generate_factual_summary("machine learning", "medium")
        """
        try:
            # Search for relevant knowledge
            query = SearchQuery(query=topic, limit=8)
            result = kb.search(query)
            
            if not result.notes:
                return {
                    "success": False,
                    "error": f"No knowledge found about '{topic}'"
                }
            
            # Prepare knowledge context
            knowledge_text = ""
            for note in result.notes:
                knowledge_text += f"**{note.title}**\n{note.content}\n\n"
            
            # Length specifications
            length_specs = {
                "short": "200 words",
                "medium": "400 words", 
                "long": "800 words"
            }
            target_length = length_specs.get(max_length, "400 words")
            
            # Create sampling prompt
            sampling_prompt = f"""Create a factual summary about "{topic}" in approximately {target_length}.

Based on this knowledge base content:

{knowledge_text[:2000]}

Requirements:
- Be accurate and factual
- Use clear, professional language
- Structure with headers and bullet points
- Include key concepts and relationships
- Cite specific information when relevant

Generate a comprehensive summary now:"""
            
            # Request LLM sampling from client
            if ctx:
                await ctx.info(f"🧠 Generating factual summary about '{topic}'...")
                
                summary_result = await ctx.sample(
                    prompt=sampling_prompt,
                    max_tokens=800 if max_length == "long" else 600 if max_length == "medium" else 300,
                    model_preferences={
                        "intelligence_priority": 0.8,  # High intelligence for accuracy
                        "speed_priority": 0.4,         # Moderate speed
                        "cost_priority": 0.2           # Lower cost priority
                    }
                )
                
                return {
                    "success": True,
                    "topic": topic,
                    "summary": summary_result.text,
                    "source_notes": len(result.notes),
                    "length": max_length,
                    "generation_method": "real_llm_sampling",
                    "model_used": getattr(summary_result, 'model', 'client_default')
                }
            else:
                return {
                    "success": False,
                    "error": "Context required for sampling - use MCP client with LLM support"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Summary generation failed: {str(e)}"
            }
    
    @server.tool()
    async def generate_creative_ideas(
        topic: str,
        idea_count: int = 5,
        ctx: Context = None
    ) -> Dict[str, Any]:
        """
        Generate creative ideas using high-temperature sampling
        
        Leverages the client's LLM with creative parameters to brainstorm
        innovative ideas and connections related to knowledge base content.
        
        Args:
            topic: Topic for idea generation
            idea_count: Number of ideas to generate (3-10)
            ctx: FastMCP context for sampling
            
        Returns:
            List of creative ideas with explanations
        """
        try:
            idea_count = max(3, min(idea_count, 10))  # Clamp between 3-10
            
            # Get knowledge context
            query = SearchQuery(query=topic, limit=5)
            result = kb.search(query)
            
            context_info = ""
            if result.notes:
                context_info = f"Existing knowledge about {topic}:\n"
                for note in result.notes[:3]:
                    context_info += f"- {note.title}: {note.content[:150]}...\n"
            
            # Creative brainstorming prompt
            brainstorm_prompt = f"""Generate {idea_count} creative and innovative ideas related to "{topic}".

{context_info}

Think outside the box and explore:
- Novel applications and use cases
- Cross-domain connections
- Future possibilities
- Unconventional approaches
- Surprising combinations

For each idea, provide:
1. A catchy title
2. Brief description (2-3 sentences)
3. Why it's innovative

Be creative, bold, and imaginative!"""

            if ctx:
                await ctx.info(f"🎨 Generating creative ideas about '{topic}'...")
                
                ideas_result = await ctx.sample(
                    prompt=brainstorm_prompt,
                    max_tokens=800,
                    model_preferences={
                        "intelligence_priority": 0.6,  # Moderate intelligence
                        "speed_priority": 0.7,         # Higher speed for ideas
                        "cost_priority": 0.3           # Moderate cost
                    },
                    # Note: FastMCP 2.0 handles temperature internally based on task
                )
                
                return {
                    "success": True,
                    "topic": topic,
                    "ideas": ideas_result.text,
                    "idea_count": idea_count,
                    "knowledge_context": len(result.notes) if result.notes else 0,
                    "generation_method": "creative_sampling"
                }
            else:
                return {
                    "success": False,
                    "error": "Context required for creative sampling"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Creative idea generation failed: {str(e)}"
            }
    
    @server.tool()
    async def generate_educational_explanation(
        concept: str,
        audience: str = "general",
        include_examples: bool = True,
        ctx: Context = None
    ) -> Dict[str, Any]:
        """
        Generate educational explanation using pedagogical sampling
        
        Creates clear, well-structured explanations tailored to specific
        audiences using the client's LLM with educational parameters.
        
        Args:
            concept: Concept to explain
            audience: Target audience (beginner, general, advanced, expert)
            include_examples: Whether to include practical examples
            ctx: FastMCP context for sampling
            
        Returns:
            Educational explanation with audience-appropriate language
        """
        try:
            # Get knowledge about the concept
            query = SearchQuery(query=concept, limit=5)
            result = kb.search(query)
            
            background_knowledge = ""
            if result.notes:
                background_knowledge = f"Background knowledge:\n"
                for note in result.notes[:3]:
                    background_knowledge += f"• {note.title}: {note.content[:200]}...\n"
            
            # Audience-specific instructions
            audience_instructions = {
                "beginner": "Use simple language, avoid jargon, explain basic terms",
                "general": "Use accessible language with some technical terms explained",  
                "advanced": "Use technical language, assume domain knowledge",
                "expert": "Use precise technical language, focus on nuanced details"
            }
            
            audience_instruction = audience_instructions.get(audience, audience_instructions["general"])
            examples_instruction = "Include practical examples and analogies" if include_examples else "Focus on clear definitions and concepts"
            
            # Educational explanation prompt
            explanation_prompt = f"""Explain "{concept}" for a {audience} audience.

{background_knowledge}

Instructions:
- {audience_instruction}
- {examples_instruction}
- Use clear structure with headers
- Start with a simple definition
- Build complexity gradually
- Include key relationships and connections
- End with practical applications

Create a comprehensive, educational explanation now:"""

            if ctx:
                await ctx.info(f"📚 Creating educational explanation of '{concept}' for {audience} audience...")
                
                explanation_result = await ctx.sample(
                    prompt=explanation_prompt,
                    max_tokens=1000,
                    model_preferences={
                        "intelligence_priority": 0.9,  # High intelligence for education
                        "speed_priority": 0.3,         # Lower speed, higher quality
                        "cost_priority": 0.1           # Quality over cost
                    }
                )
                
                return {
                    "success": True,
                    "concept": concept,
                    "explanation": explanation_result.text,
                    "audience": audience,
                    "includes_examples": include_examples,
                    "knowledge_sources": len(result.notes) if result.notes else 0,
                    "generation_method": "educational_sampling"
                }
            else:
                return {
                    "success": False,
                    "error": "Context required for educational explanation generation"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Educational explanation generation failed: {str(e)}"
            }
    
    @server.tool()
    async def generate_study_quiz(
        topic: str,
        question_count: int = 5,
        difficulty: str = "medium",
        ctx: Context = None
    ) -> Dict[str, Any]:
        """
        Generate study quiz using structured sampling
        
        Creates educational quizzes based on knowledge base content
        using the client's LLM with appropriate parameters for assessment.
        
        Args:
            topic: Topic for quiz questions
            question_count: Number of questions (3-10)
            difficulty: Question difficulty (easy, medium, hard)
            ctx: FastMCP context for sampling
            
        Returns:
            Generated quiz with questions and answers
        """
        try:
            question_count = max(3, min(question_count, 10))
            
            # Get comprehensive knowledge
            query = SearchQuery(query=topic, limit=10)
            result = kb.search(query)
            
            if not result.notes:
                return {
                    "success": False,
                    "error": f"Insufficient knowledge about '{topic}' to create quiz"
                }
            
            # Prepare quiz content
            quiz_content = f"Quiz content about {topic}:\n"
            for note in result.notes[:6]:
                quiz_content += f"• {note.title}: {note.content[:250]}...\n"
            
            # Difficulty specifications
            difficulty_specs = {
                "easy": "Basic recall questions, straightforward concepts",
                "medium": "Application and analysis questions, moderate complexity",
                "hard": "Synthesis and evaluation questions, complex reasoning"
            }
            
            difficulty_spec = difficulty_specs.get(difficulty, difficulty_specs["medium"])
            
            # Quiz generation prompt
            quiz_prompt = f"""Create a {difficulty} difficulty quiz about "{topic}" with {question_count} questions.

Based on this content:
{quiz_content}

Requirements:
- {difficulty_spec}
- Mix question types: multiple choice, true/false, short answer
- Provide correct answers and brief explanations
- Questions should test understanding, not just memorization
- Make questions engaging and educational

Format:
Question 1: [Question text]
A) Option A
B) Option B  
C) Option C
D) Option D
Answer: [Correct answer with explanation]

Generate the complete quiz now:"""

            if ctx:
                await ctx.info(f"📝 Creating {difficulty} quiz about '{topic}' ({question_count} questions)...")
                
                quiz_result = await ctx.sample(
                    prompt=quiz_prompt,
                    max_tokens=1200,
                    model_preferences={
                        "intelligence_priority": 0.8,  # High intelligence for accuracy
                        "speed_priority": 0.5,         # Balanced speed
                        "cost_priority": 0.2           # Quality focus
                    }
                )
                
                return {
                    "success": True,
                    "topic": topic,
                    "quiz": quiz_result.text,
                    "question_count": question_count,
                    "difficulty": difficulty,
                    "knowledge_sources": len(result.notes),
                    "generation_method": "structured_sampling"
                }
            else:
                return {
                    "success": False,
                    "error": "Context required for quiz generation"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Quiz generation failed: {str(e)}"
            }
    
    @server.tool()
    async def analyze_knowledge_connections(
        primary_topic: str,
        secondary_topic: str = None,
        analysis_type: str = "relationships",
        ctx: Context = None
    ) -> Dict[str, Any]:
        """
        Analyze connections between knowledge using analytical sampling
        
        Uses the client's LLM to find and explain relationships between
        different concepts in the knowledge base.
        
        Args:
            primary_topic: Main topic to analyze
            secondary_topic: Optional second topic for comparison
            analysis_type: Type of analysis (relationships, compare, contrast, synthesis)
            ctx: FastMCP context for sampling
            
        Returns:
            Detailed analysis of knowledge connections
        """
        try:
            # Search for both topics
            primary_query = SearchQuery(query=primary_topic, limit=6)
            primary_result = kb.search(primary_query)
            
            analysis_content = f"Knowledge about {primary_topic}:\n"
            for note in primary_result.notes[:4]:
                analysis_content += f"• {note.title}: {note.content[:200]}...\n"
            
            if secondary_topic:
                secondary_query = SearchQuery(query=secondary_topic, limit=6)
                secondary_result = kb.search(secondary_query)
                
                analysis_content += f"\nKnowledge about {secondary_topic}:\n"
                for note in secondary_result.notes[:4]:
                    analysis_content += f"• {note.title}: {note.content[:200]}...\n"
            
            # Analysis type instructions
            analysis_instructions = {
                "relationships": "Find and explain connections, dependencies, and relationships",
                "compare": "Compare similarities, common elements, and shared characteristics", 
                "contrast": "Highlight differences, distinctions, and contrasting elements",
                "synthesis": "Synthesize information to create new insights and understanding"
            }
            
            analysis_instruction = analysis_instructions.get(analysis_type, analysis_instructions["relationships"])
            
            # Analysis prompt
            if secondary_topic:
                analysis_prompt = f"""Analyze the {analysis_type} between "{primary_topic}" and "{secondary_topic}".

{analysis_content}

Task: {analysis_instruction}

Provide:
1. Key connections or comparisons
2. Detailed explanations
3. Practical implications
4. Insights and conclusions

Create a thorough analysis now:"""
            else:
                analysis_prompt = f"""Analyze the internal {analysis_type} within "{primary_topic}".

{analysis_content}

Task: {analysis_instruction} within this domain

Provide:
1. Internal connections and patterns
2. Key relationships between concepts
3. Hierarchical structures
4. Emerging insights

Create a comprehensive analysis now:"""

            if ctx:
                topics_desc = f"'{primary_topic}'" + (f" and '{secondary_topic}'" if secondary_topic else "")
                await ctx.info(f"🔍 Analyzing {analysis_type} between {topics_desc}...")
                
                analysis_result = await ctx.sample(
                    prompt=analysis_prompt,
                    max_tokens=1000,
                    model_preferences={
                        "intelligence_priority": 0.9,  # Highest intelligence for analysis
                        "speed_priority": 0.2,         # Lowest speed priority for quality
                        "cost_priority": 0.1           # Quality over cost for analysis
                    }
                )
                
                return {
                    "success": True,
                    "primary_topic": primary_topic,
                    "secondary_topic": secondary_topic,
                    "analysis_type": analysis_type,
                    "analysis": analysis_result.text,
                    "knowledge_sources": {
                        "primary": len(primary_result.notes),
                        "secondary": len(secondary_result.notes) if secondary_topic else 0
                    },
                    "generation_method": "analytical_sampling"
                }
            else:
                return {
                    "success": False,
                    "error": "Context required for knowledge analysis"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Knowledge analysis failed: {str(e)}"
            }
    
    print(f"🎲 Registered {6} real sampling tools using FastMCP 2.0 ctx.sample()")