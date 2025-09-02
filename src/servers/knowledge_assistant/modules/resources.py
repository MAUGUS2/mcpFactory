# 📁 Resources Module - MCP Resource Definitions
# Implements resource access patterns for the knowledge base

from typing import List, Optional
from fastmcp import FastMCP
from core import KnowledgeBase, SearchQuery

# ═══════════════════════════════════════════════════════════════
# 📁 RESOURCE REGISTRATION
# ═══════════════════════════════════════════════════════════════

def register_resources(server: FastMCP, kb: KnowledgeBase):
    """
    Register all resources with the MCP server
    
    Resources provide direct access to data through URIs.
    They're different from tools - resources are for data access,
    tools are for actions.
    
    Architecture Note:
    Resources follow REST-like patterns with URIs that describe
    the data being accessed. They should be idempotent and cacheable.
    
    URI Pattern: knowledge://[type]/[identifier]
    
    Args:
        server: FastMCP server instance
        kb: KnowledgeBase instance
    """
    
    # ═══════════════════════════════════════════════════════════════
    # 📝 NOTE RESOURCES
    # ═══════════════════════════════════════════════════════════════
    
    @server.resource("knowledge://notes/{note_id}")
    async def get_note_resource(note_id: str) -> str:
        """
        Access a specific note by ID
        
        This resource provides direct access to note content.
        Use this when you need to retrieve a specific note.
        
        Args:
            note_id: Unique note identifier
            
        Returns:
            Note content in markdown format
            
        Example URI: knowledge://notes/note_abc123
        """
        note = kb.get_note(note_id)
        
        if not note:
            return f"# Note Not Found\n\nNo note found with ID: {note_id}"
        
        # Format note as markdown
        markdown = f"""# {note.title}

**Type:** {note.type}  
**Tags:** {', '.join(note.tags) if note.tags else 'None'}  
**Created:** {note.created_at.strftime('%Y-%m-%d %H:%M')}  
**Updated:** {note.updated_at.strftime('%Y-%m-%d %H:%M')}

## Content

{note.content}

## References

{chr(10).join(f"- {ref}" for ref in note.references) if note.references else "No references"}

---
*Note ID: {note.id}*
"""
        return markdown
    
    @server.resource("knowledge://topics/{topic}")
    async def get_topic_resource(topic: str) -> str:
        """
        Access all knowledge about a specific topic
        
        This resource aggregates all notes related to a topic.
        
        Args:
            topic: Topic name to retrieve
            
        Returns:
            Aggregated knowledge about the topic
            
        Example URI: knowledge://topics/machine_learning
        """
        # Search for notes about this topic
        query = SearchQuery(query=topic, limit=20)
        result = kb.search(query)
        
        if not result.notes:
            return f"# Topic: {topic}\n\nNo knowledge found about this topic."
        
        # Format as structured markdown
        markdown = f"""# Topic: {topic}

**Total Notes:** {result.total}  
**Last Updated:** {max(n.updated_at for n in result.notes).strftime('%Y-%m-%d')}

## Knowledge Base

"""
        
        # Group by type for better organization
        notes_by_type = {}
        for note in result.notes:
            if note.type not in notes_by_type:
                notes_by_type[note.type] = []
            notes_by_type[note.type].append(note)
        
        # Add sections by type
        for note_type, notes in notes_by_type.items():
            markdown += f"\n### {note_type.title()}\n\n"
            for note in notes:
                markdown += f"""#### {note.title}
*ID: {note.id} | Tags: {', '.join(note.tags)}*

{note.content[:300]}...

---

"""
        
        return markdown
    
    @server.resource("knowledge://recent")
    async def get_recent_resource() -> str:
        """
        Access recently added or updated notes
        
        This resource shows the most recent knowledge additions.
        
        Returns:
            Recent notes in chronological order
            
        Example URI: knowledge://recent
        """
        stats = kb.get_statistics()
        
        if not stats.recent_notes:
            return "# Recent Notes\n\nNo notes in the knowledge base yet."
        
        markdown = f"""# Recent Knowledge

**Last 5 Additions:**

"""
        
        for note in stats.recent_notes:
            markdown += f"""## {note.title}

**Added:** {note.created_at.strftime('%Y-%m-%d %H:%M')}  
**Type:** {note.type} | **Tags:** {', '.join(note.tags)}

{note.content[:200]}...

[Full Note](knowledge://notes/{note.id})

---

"""
        
        return markdown
    
    @server.resource("knowledge://tags/{tag}")
    async def get_tag_resource(tag: str) -> str:
        """
        Access all notes with a specific tag
        
        This resource filters knowledge by tag.
        
        Args:
            tag: Tag to filter by
            
        Returns:
            All notes with the specified tag
            
        Example URI: knowledge://tags/python
        """
        notes = kb.search_by_tags([tag])
        
        if not notes:
            return f"# Tag: {tag}\n\nNo notes found with this tag."
        
        markdown = f"""# Tag: {tag}

**Total Notes:** {len(notes)}

## Tagged Knowledge

"""
        
        for note in notes:
            markdown += f"""### {note.title}

**Type:** {note.type} | **Other Tags:** {', '.join(t for t in note.tags if t != tag)}

{note.content[:200]}...

[Full Note](knowledge://notes/{note.id})

---

"""
        
        return markdown
    
    # ═══════════════════════════════════════════════════════════════
    # 📊 STATISTICS RESOURCES
    # ═══════════════════════════════════════════════════════════════
    
    @server.resource("knowledge://stats")
    async def get_stats_resource() -> str:
        """
        Access knowledge base statistics
        
        This resource provides an overview of the entire knowledge base.
        
        Returns:
            Statistics and insights about stored knowledge
            
        Example URI: knowledge://stats
        """
        stats = kb.get_statistics()
        
        markdown = f"""# Knowledge Base Statistics

**Total Notes:** {stats.total_notes}  
**Last Updated:** {stats.last_updated.strftime('%Y-%m-%d %H:%M')}

## Notes by Type

"""
        
        for note_type, count in stats.notes_by_type.items():
            percentage = (count / stats.total_notes * 100) if stats.total_notes > 0 else 0
            markdown += f"- **{note_type}:** {count} ({percentage:.1f}%)\n"
        
        markdown += "\n## Top Tags\n\n"
        
        for tag, count in stats.top_tags[:10]:
            markdown += f"- **{tag}:** {count} notes\n"
        
        markdown += "\n## Recent Additions\n\n"
        
        for note in stats.recent_notes[:5]:
            markdown += f"- [{note.title}](knowledge://notes/{note.id}) - {note.created_at.strftime('%Y-%m-%d')}\n"
        
        return markdown
    
    @server.resource("knowledge://index")
    async def get_index_resource() -> str:
        """
        Access the knowledge base index
        
        This resource provides a complete index of all stored knowledge.
        
        Returns:
            Structured index of all notes
            
        Example URI: knowledge://index
        """
        all_notes = list(kb._notes_cache.values())
        
        if not all_notes:
            return "# Knowledge Index\n\nThe knowledge base is empty."
        
        # Sort by title for easy navigation
        all_notes.sort(key=lambda n: n.title.lower())
        
        markdown = """# Knowledge Base Index

## Complete Note Directory

"""
        
        # Group by first letter for alphabetical index
        current_letter = ""
        for note in all_notes:
            first_letter = note.title[0].upper()
            if first_letter != current_letter:
                current_letter = first_letter
                markdown += f"\n### {current_letter}\n\n"
            
            markdown += f"- **[{note.title}](knowledge://notes/{note.id})** "
            markdown += f"(*{note.type}*) - Tags: {', '.join(note.tags) if note.tags else 'none'}\n"
        
        markdown += f"\n---\n*Total: {len(all_notes)} notes*"
        
        return markdown
    
    @server.resource("knowledge://help")
    async def get_help_resource() -> str:
        """
        Access help documentation for the knowledge base
        
        This resource provides usage instructions and examples.
        
        Returns:
            Help documentation
            
        Example URI: knowledge://help
        """
        return """# Knowledge Base Help

## Available Resources

### Note Access
- `knowledge://notes/{id}` - Access specific note by ID
- `knowledge://topics/{topic}` - All notes about a topic
- `knowledge://tags/{tag}` - All notes with a specific tag
- `knowledge://recent` - Recently added notes
- `knowledge://index` - Complete alphabetical index
- `knowledge://stats` - Knowledge base statistics

## Available Tools

### Note Management
- `add_note` - Add new knowledge
- `search_knowledge` - Search with filters
- `get_note_details` - Get full note details
- `update_note` - Modify existing note
- `delete_note` - Remove a note

### Organization
- `get_related_notes` - Find related knowledge
- `create_study_plan` - Generate learning path
- `summarize_topic` - Create topic summary
- `get_all_tags` - List all tags
- `search_by_tags` - Find notes by tags

## Usage Examples

### Adding Knowledge
```
add_note(
    title="Python Decorators",
    content="Decorators are functions that modify...",
    type="tutorial",
    tags=["python", "programming", "advanced"]
)
```

### Searching
```
search_knowledge(
    query="machine learning",
    tags=["ai"],
    limit=10
)
```

### Creating Study Plans
```
create_study_plan(
    topic="web development",
    user_id="student123"
)
```

## Tips
- Use tags liberally for better organization
- Different note types help structure learning
- Study plans adapt to available knowledge
- Resources provide quick read-only access
- Tools perform actions and modifications
"""
    
    print(f"📁 Registered {7} knowledge resources")