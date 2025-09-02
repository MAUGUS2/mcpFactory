# 🧠 Knowledge Base - Core Storage and Retrieval System
# Manages all knowledge storage, retrieval, and organization

import json
import uuid
from pathlib import Path
from typing import List, Optional, Dict, Any
from datetime import datetime

from .data_models import (
    Note, NoteType, SearchQuery, SearchResult, 
    StudyPlan, StudyPlanItem, KnowledgeStats
)

# ═══════════════════════════════════════════════════════════════
# 📚 KNOWLEDGE BASE CLASS
# ═══════════════════════════════════════════════════════════════

class KnowledgeBase:
    """
    Central knowledge storage and management system
    
    This class handles all CRUD operations for notes, searching,
    and knowledge organization. In production, this would use a
    real database, but for demo purposes we use JSON files.
    
    Architecture Notes:
    - Repository pattern for data access
    - In-memory caching for performance
    - File-based persistence for simplicity
    - Thread-safe operations (in production)
    """
    
    def __init__(self, data_dir: str = "./data"):
        """
        Initialize the knowledge base
        
        Args:
            data_dir: Directory to store knowledge files
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        
        # In-memory cache for faster access
        self._notes_cache: Dict[str, Note] = {}
        self._tags_index: Dict[str, List[str]] = {}  # tag -> note_ids
        
        # Load existing data
        self._load_knowledge()
        
        print(f"📚 Knowledge Base initialized with {len(self._notes_cache)} notes")
    
    # ═══════════════════════════════════════════════════════════════
    # 📝 CRUD OPERATIONS
    # ═══════════════════════════════════════════════════════════════
    
    def add_note(self, 
                 title: str, 
                 content: str,
                 type: NoteType = NoteType.CONCEPT,
                 tags: List[str] = None,
                 references: List[str] = None,
                 metadata: Dict[str, Any] = None) -> Note:
        """
        Add a new note to the knowledge base
        
        This method creates a new note with a unique ID and indexes
        it for fast retrieval.
        
        Args:
            title: Note title
            content: Note content
            type: Type of note
            tags: List of tags
            references: Related references
            metadata: Additional metadata
            
        Returns:
            Created Note object
        """
        # Generate unique ID
        note_id = f"note_{uuid.uuid4().hex[:8]}"
        
        # Create note object
        note = Note(
            id=note_id,
            title=title,
            content=content,
            type=type,
            tags=tags or [],
            references=references or [],
            metadata=metadata or {},
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # Add to cache
        self._notes_cache[note_id] = note
        
        # Update tag index
        for tag in note.tags:
            if tag not in self._tags_index:
                self._tags_index[tag] = []
            self._tags_index[tag].append(note_id)
        
        # Persist to disk
        self._save_note(note)
        
        print(f"✅ Added note: {note.title} (ID: {note.id})")
        return note
    
    def get_note(self, note_id: str) -> Optional[Note]:
        """
        Retrieve a note by ID
        
        Args:
            note_id: Unique note identifier
            
        Returns:
            Note object or None if not found
        """
        return self._notes_cache.get(note_id)
    
    def update_note(self, note_id: str, **updates) -> Optional[Note]:
        """
        Update an existing note
        
        Args:
            note_id: Note to update
            **updates: Fields to update
            
        Returns:
            Updated Note or None if not found
        """
        note = self.get_note(note_id)
        if not note:
            return None
        
        # Update fields
        for key, value in updates.items():
            if hasattr(note, key):
                setattr(note, key, value)
        
        # Update timestamp
        note.updated_at = datetime.now()
        
        # Save changes
        self._save_note(note)
        
        print(f"📝 Updated note: {note.title}")
        return note
    
    def delete_note(self, note_id: str) -> bool:
        """
        Delete a note from the knowledge base
        
        Args:
            note_id: Note to delete
            
        Returns:
            True if deleted, False if not found
        """
        if note_id not in self._notes_cache:
            return False
        
        note = self._notes_cache[note_id]
        
        # Remove from tag index
        for tag in note.tags:
            if tag in self._tags_index:
                self._tags_index[tag].remove(note_id)
        
        # Remove from cache
        del self._notes_cache[note_id]
        
        # Delete file
        note_file = self.data_dir / f"{note_id}.json"
        if note_file.exists():
            note_file.unlink()
        
        print(f"🗑️ Deleted note: {note.title}")
        return True
    
    # ═══════════════════════════════════════════════════════════════
    # 🔍 SEARCH OPERATIONS
    # ═══════════════════════════════════════════════════════════════
    
    def search(self, query: SearchQuery) -> SearchResult:
        """
        Search notes with advanced filtering
        
        This implements a simple but effective search algorithm:
        1. Text search in title and content
        2. Tag filtering
        3. Type filtering
        4. Date range filtering
        5. Relevance scoring
        
        Args:
            query: Search query with filters
            
        Returns:
            SearchResult with matching notes and scores
        """
        results = []
        scores = {}
        
        # Convert query to lowercase for case-insensitive search
        search_text = query.query.lower()
        
        for note_id, note in self._notes_cache.items():
            # Calculate relevance score
            score = 0.0
            
            # Text matching (title has higher weight)
            if search_text in note.title.lower():
                score += 2.0  # Title match is more important
            if search_text in note.content.lower():
                score += 1.0
            
            # Tag filtering
            if query.tags:
                matching_tags = set(query.tags) & set(note.tags)
                if not matching_tags:
                    continue  # Skip if no tag matches
                score += len(matching_tags) * 0.5
            
            # Type filtering
            if query.type and note.type != query.type:
                continue
            
            # Date filtering
            if query.date_from and note.created_at < query.date_from:
                continue
            if query.date_to and note.created_at > query.date_to:
                continue
            
            # Only include if there's a match
            if score > 0 or not search_text:
                results.append(note)
                scores[note.id] = score
        
        # Sort by relevance score
        results.sort(key=lambda n: scores.get(n.id, 0), reverse=True)
        
        # Apply limit
        results = results[:query.limit]
        
        return SearchResult(
            notes=results,
            total=len(results),
            query=query,
            scores={n.id: scores.get(n.id, 0) for n in results}
        )
    
    def search_by_tags(self, tags: List[str]) -> List[Note]:
        """
        Quick search by tags using index
        
        Args:
            tags: Tags to search for
            
        Returns:
            List of notes with any of the tags
        """
        note_ids = set()
        for tag in tags:
            if tag in self._tags_index:
                note_ids.update(self._tags_index[tag])
        
        return [self._notes_cache[nid] for nid in note_ids]
    
    def get_related_notes(self, note_id: str, limit: int = 5) -> List[Note]:
        """
        Find notes related to a given note
        
        Uses tags and references to find relationships
        
        Args:
            note_id: Source note ID
            limit: Maximum related notes to return
            
        Returns:
            List of related notes
        """
        source_note = self.get_note(note_id)
        if not source_note:
            return []
        
        related_scores = {}
        
        # Find notes with common tags
        for tag in source_note.tags:
            for related_id in self._tags_index.get(tag, []):
                if related_id != note_id:
                    related_scores[related_id] = related_scores.get(related_id, 0) + 1
        
        # Sort by score and get top results
        sorted_ids = sorted(related_scores.keys(), 
                          key=lambda x: related_scores[x], 
                          reverse=True)[:limit]
        
        return [self._notes_cache[nid] for nid in sorted_ids]
    
    # ═══════════════════════════════════════════════════════════════
    # 📊 ANALYTICS & INSIGHTS
    # ═══════════════════════════════════════════════════════════════
    
    def get_statistics(self) -> KnowledgeStats:
        """
        Generate statistics about the knowledge base
        
        Provides insights into the stored knowledge
        
        Returns:
            KnowledgeStats object with analytics
        """
        # Count notes by type
        notes_by_type = {}
        for note in self._notes_cache.values():
            notes_by_type[note.type] = notes_by_type.get(note.type, 0) + 1
        
        # Get top tags
        tag_counts = {tag: len(ids) for tag, ids in self._tags_index.items()}
        top_tags = sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        
        # Get recent notes
        sorted_notes = sorted(self._notes_cache.values(), 
                            key=lambda n: n.created_at, 
                            reverse=True)
        recent_notes = sorted_notes[:5]
        
        return KnowledgeStats(
            total_notes=len(self._notes_cache),
            notes_by_type=notes_by_type,
            top_tags=top_tags,
            recent_notes=recent_notes,
            last_updated=datetime.now()
        )
    
    def create_study_plan(self, topic: str, user_id: str) -> StudyPlan:
        """
        Generate a study plan for a topic
        
        Creates a structured learning path based on available notes
        
        Args:
            topic: Topic to study
            user_id: User requesting the plan
            
        Returns:
            StudyPlan object with learning path
        """
        # Search for relevant notes
        query = SearchQuery(query=topic, limit=20)
        search_result = self.search(query)
        
        # Group notes by type for structured learning
        notes_by_type = {}
        for note in search_result.notes:
            if note.type not in notes_by_type:
                notes_by_type[note.type] = []
            notes_by_type[note.type].append(note)
        
        # Create study plan items (ordered by type priority)
        items = []
        order = 1
        
        # Priority order for learning
        type_order = [
            NoteType.CONCEPT,     # Start with concepts
            NoteType.TUTORIAL,    # Then tutorials
            NoteType.REFERENCE,   # Reference material
            NoteType.RESEARCH,    # Deep dive research
            NoteType.IDEA        # Creative applications
        ]
        
        for note_type in type_order:
            if note_type in notes_by_type:
                for note in notes_by_type[note_type]:
                    item = StudyPlanItem(
                        order=order,
                        title=f"Study: {note.title}",
                        description=f"Learn about {note.title} ({note.type})",
                        resources=[note.id],
                        estimated_time=self._estimate_reading_time(note.content),
                        completed=False
                    )
                    items.append(item)
                    order += 1
        
        # Calculate total time
        total_time = sum(item.estimated_time for item in items)
        
        # Create study plan
        plan = StudyPlan(
            id=f"plan_{uuid.uuid4().hex[:8]}",
            topic=topic,
            description=f"Comprehensive study plan for {topic}",
            items=items,
            total_time=total_time,
            created_at=datetime.now(),
            user_id=user_id
        )
        
        print(f"📚 Created study plan: {plan.topic} ({len(items)} items, {total_time} min)")
        return plan
    
    # ═══════════════════════════════════════════════════════════════
    # 💾 PERSISTENCE HELPERS
    # ═══════════════════════════════════════════════════════════════
    
    def _save_note(self, note: Note):
        """Save note to disk"""
        note_file = self.data_dir / f"{note.id}.json"
        with open(note_file, 'w') as f:
            json.dump(note.model_dump(), f, indent=2, default=str)
    
    def _load_knowledge(self):
        """Load all notes from disk"""
        for note_file in self.data_dir.glob("note_*.json"):
            try:
                with open(note_file, 'r') as f:
                    data = json.load(f)
                    # Convert datetime strings back to datetime objects
                    data['created_at'] = datetime.fromisoformat(data['created_at'])
                    data['updated_at'] = datetime.fromisoformat(data['updated_at'])
                    note = Note(**data)
                    self._notes_cache[note.id] = note
                    
                    # Rebuild tag index
                    for tag in note.tags:
                        if tag not in self._tags_index:
                            self._tags_index[tag] = []
                        self._tags_index[tag].append(note.id)
            except Exception as e:
                print(f"⚠️ Error loading {note_file}: {e}")
    
    def _estimate_reading_time(self, content: str) -> int:
        """
        Estimate reading time in minutes
        
        Assumes average reading speed of 200 words per minute
        """
        word_count = len(content.split())
        return max(1, word_count // 200)  # Minimum 1 minute