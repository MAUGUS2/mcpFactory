# 🛠️ Tools Module - All MCP Tool Definitions
# Implements all the actions users can perform

from typing import List, Optional, Dict, Any
from fastmcp import FastMCP
from core import KnowledgeBase, Note, NoteType, SearchQuery, SearchResult

# ═══════════════════════════════════════════════════════════════
# 🛠️ TOOL REGISTRATION
# ═══════════════════════════════════════════════════════════════

def register_tools(server: FastMCP, kb: KnowledgeBase):
    """
    Register all tools with the MCP server
    
    This function defines all available tools that clients can call.
    Each tool represents a specific action or capability.
    
    Architecture Note:
    Tools are the primary way clients interact with the server.
    They should be atomic, well-defined actions with clear inputs/outputs.
    
    Args:
        server: FastMCP server instance
        kb: KnowledgeBase instance
    """
    
    # ═══════════════════════════════════════════════════════════════
    # 📝 NOTE MANAGEMENT TOOLS
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def add_note(
        title: str,
        content: str,
        type: str = "concept",
        tags: List[str] = None,
        references: List[str] = None
    ) -> Dict[str, Any]:
        """
        Add a new note to the knowledge base
        
        This tool creates a new piece of knowledge in the system.
        Use it to store concepts, ideas, references, or any knowledge.
        
        Args:
            title: Note title (required)
            content: Note content (required)
            type: Type of note (concept, reference, idea, tutorial, research, meeting, personal)
            tags: List of tags for categorization
            references: List of related URLs or references
            
        Returns:
            Created note with ID and metadata
            
        Example:
            add_note(
                title="MCP Protocol Basics",
                content="MCP is a protocol for LLM-tool communication...",
                type="concept",
                tags=["mcp", "protocol", "ai"]
            )
        """
        try:
            # Convert type string to enum
            note_type = NoteType(type.lower())
            
            # Create note in knowledge base
            note = kb.add_note(
                title=title,
                content=content,
                type=note_type,
                tags=tags or [],
                references=references or []
            )
            
            return {
                "success": True,
                "note": note.model_dump(),
                "message": f"Successfully added note: {note.title}"
            }
            
        except ValueError as e:
            return {
                "success": False,
                "error": f"Invalid note type: {type}. Must be one of: {[t.value for t in NoteType]}",
                "message": str(e)
            }
        except Exception as e:
            return {
                "success": False,
                "error": "Failed to add note",
                "message": str(e)
            }
    
    @server.tool()
    async def search_knowledge(
        query: str,
        tags: List[str] = None,
        type: str = None,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Search the knowledge base with advanced filters
        
        This tool searches through all stored knowledge using text matching,
        tags, and other filters. Results are ranked by relevance.
        
        Args:
            query: Search query text
            tags: Filter by specific tags
            type: Filter by note type
            limit: Maximum results to return (1-100)
            
        Returns:
            Search results with relevance scores
            
        Example:
            search_knowledge(
                query="machine learning",
                tags=["ai", "ml"],
                limit=5
            )
        """
        try:
            # Create search query
            search_query = SearchQuery(
                query=query,
                tags=tags,
                type=NoteType(type.lower()) if type else None,
                limit=min(limit, 100)  # Cap at 100
            )
            
            # Execute search
            result = kb.search(search_query)
            
            # Format results
            formatted_notes = [
                {
                    "id": note.id,
                    "title": note.title,
                    "content": note.content[:200] + "..." if len(note.content) > 200 else note.content,
                    "type": note.type,
                    "tags": note.tags,
                    "score": result.scores.get(note.id, 0)
                }
                for note in result.notes
            ]
            
            return {
                "success": True,
                "total": result.total,
                "results": formatted_notes,
                "query": query
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": "Search failed",
                "message": str(e)
            }
    
    @server.tool()
    async def get_note_details(note_id: str) -> Dict[str, Any]:
        """
        Get complete details of a specific note
        
        Retrieves full content and metadata for a note by its ID.
        
        Args:
            note_id: Unique note identifier
            
        Returns:
            Complete note details or error if not found
        """
        note = kb.get_note(note_id)
        
        if note:
            return {
                "success": True,
                "note": note.model_dump()
            }
        else:
            return {
                "success": False,
                "error": "Note not found",
                "message": f"No note found with ID: {note_id}"
            }
    
    @server.tool()
    async def update_note(
        note_id: str,
        title: str = None,
        content: str = None,
        tags: List[str] = None
    ) -> Dict[str, Any]:
        """
        Update an existing note
        
        Modifies specific fields of an existing note.
        
        Args:
            note_id: Note to update
            title: New title (optional)
            content: New content (optional)
            tags: New tags (optional)
            
        Returns:
            Updated note or error
        """
        updates = {}
        if title: updates["title"] = title
        if content: updates["content"] = content
        if tags is not None: updates["tags"] = tags
        
        note = kb.update_note(note_id, **updates)
        
        if note:
            return {
                "success": True,
                "note": note.model_dump(),
                "message": "Note updated successfully"
            }
        else:
            return {
                "success": False,
                "error": "Note not found",
                "message": f"No note found with ID: {note_id}"
            }
    
    @server.tool()
    async def delete_note(note_id: str) -> Dict[str, Any]:
        """
        Delete a note from the knowledge base
        
        Permanently removes a note from the system.
        
        Args:
            note_id: Note to delete
            
        Returns:
            Success status
        """
        success = kb.delete_note(note_id)
        
        if success:
            return {
                "success": True,
                "message": f"Note {note_id} deleted successfully"
            }
        else:
            return {
                "success": False,
                "error": "Note not found",
                "message": f"No note found with ID: {note_id}"
            }
    
    # ═══════════════════════════════════════════════════════════════
    # 📚 KNOWLEDGE ORGANIZATION TOOLS
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def get_related_notes(note_id: str, limit: int = 5) -> Dict[str, Any]:
        """
        Find notes related to a specific note
        
        Uses tags and content similarity to find related knowledge.
        
        Args:
            note_id: Source note ID
            limit: Maximum related notes to return
            
        Returns:
            List of related notes
        """
        related = kb.get_related_notes(note_id, limit)
        
        if not related:
            return {
                "success": False,
                "message": "No related notes found or note doesn't exist"
            }
        
        formatted_notes = [
            {
                "id": note.id,
                "title": note.title,
                "preview": note.content[:100] + "...",
                "tags": note.tags
            }
            for note in related
        ]
        
        return {
            "success": True,
            "source_id": note_id,
            "related": formatted_notes
        }
    
    @server.tool()
    async def create_study_plan(topic: str, user_id: str) -> Dict[str, Any]:
        """
        Generate a structured study plan for a topic
        
        Creates a learning path based on available knowledge,
        organized from basic concepts to advanced topics.
        
        Args:
            topic: Topic to study
            user_id: User requesting the plan
            
        Returns:
            Study plan with ordered learning items
            
        Example:
            create_study_plan(
                topic="machine learning",
                user_id="user123"
            )
        """
        plan = kb.create_study_plan(topic, user_id)
        
        return {
            "success": True,
            "plan": {
                "id": plan.id,
                "topic": plan.topic,
                "description": plan.description,
                "total_time_minutes": plan.total_time,
                "items": [
                    {
                        "order": item.order,
                        "title": item.title,
                        "description": item.description,
                        "estimated_time": item.estimated_time
                    }
                    for item in plan.items
                ]
            },
            "message": f"Created study plan with {len(plan.items)} items"
        }
    
    @server.tool()
    async def get_knowledge_stats() -> Dict[str, Any]:
        """
        Get statistics about the knowledge base
        
        Provides insights into stored knowledge including
        total notes, top tags, and recent additions.
        
        Returns:
            Knowledge base statistics
        """
        stats = kb.get_statistics()
        
        return {
            "success": True,
            "stats": {
                "total_notes": stats.total_notes,
                "notes_by_type": stats.notes_by_type,
                "top_tags": [
                    {"tag": tag, "count": count}
                    for tag, count in stats.top_tags
                ],
                "recent_notes": [
                    {
                        "id": note.id,
                        "title": note.title,
                        "created": note.created_at.isoformat()
                    }
                    for note in stats.recent_notes
                ]
            }
        }
    
    @server.tool()
    async def summarize_topic(topic: str, max_length: int = 500) -> Dict[str, Any]:
        """
        Generate a summary of knowledge about a topic
        
        Searches for relevant notes and creates a coherent summary.
        
        Args:
            topic: Topic to summarize
            max_length: Maximum summary length in characters
            
        Returns:
            Topic summary based on available knowledge
        """
        # Search for relevant notes
        query = SearchQuery(query=topic, limit=10)
        result = kb.search(query)
        
        if not result.notes:
            return {
                "success": False,
                "message": f"No knowledge found about '{topic}'"
            }
        
        # Create summary from top notes
        summary_parts = []
        for note in result.notes[:3]:  # Use top 3 most relevant
            summary_parts.append(f"**{note.title}**: {note.content[:150]}...")
        
        summary = "\n\n".join(summary_parts)
        
        # Truncate to max length
        if len(summary) > max_length:
            summary = summary[:max_length-3] + "..."
        
        return {
            "success": True,
            "topic": topic,
            "summary": summary,
            "sources": [note.id for note in result.notes[:3]],
            "total_notes": result.total
        }
    
    # ═══════════════════════════════════════════════════════════════
    # 🏷️ TAG MANAGEMENT TOOLS
    # ═══════════════════════════════════════════════════════════════
    
    @server.tool()
    async def get_all_tags() -> Dict[str, Any]:
        """
        Get all tags used in the knowledge base
        
        Returns a list of all tags with usage counts.
        
        Returns:
            All tags with their usage frequency
        """
        tag_counts = {
            tag: len(note_ids) 
            for tag, note_ids in kb._tags_index.items()
        }
        
        sorted_tags = sorted(
            tag_counts.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        return {
            "success": True,
            "tags": [
                {"tag": tag, "count": count}
                for tag, count in sorted_tags
            ],
            "total_tags": len(sorted_tags)
        }
    
    @server.tool()
    async def search_by_tags(tags: List[str]) -> Dict[str, Any]:
        """
        Find all notes with specific tags
        
        Quick search using tag index for fast retrieval.
        
        Args:
            tags: List of tags to search for
            
        Returns:
            Notes containing any of the specified tags
        """
        notes = kb.search_by_tags(tags)
        
        formatted_notes = [
            {
                "id": note.id,
                "title": note.title,
                "type": note.type,
                "tags": note.tags
            }
            for note in notes
        ]
        
        return {
            "success": True,
            "query_tags": tags,
            "results": formatted_notes,
            "total": len(notes)
        }
    
    print(f"🛠️ Registered {11} knowledge management tools")