# 📊 Data Loader - Sample Data Initialization
# Loads sample knowledge data on server startup

import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime
from .data_models import Note, NoteType
from .knowledge_base import KnowledgeBase

def load_sample_data(kb: KnowledgeBase, data_file: str = None) -> int:
    """
    Load sample data into the knowledge base
    
    Args:
        kb: KnowledgeBase instance
        data_file: Path to JSON data file (optional)
        
    Returns:
        Number of notes loaded
    """
    
    if data_file is None:
        # Default to sample data file
        data_file = Path(__file__).parent.parent / "data" / "sample_notes.json"
    
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            sample_data = json.load(f)
        
        loaded_count = 0
        
        for note_data in sample_data:
            try:
                # Check if note already exists
                existing_note = kb.get_note(note_data['id'])
                if existing_note:
                    print(f"📋 Note {note_data['id']} already exists, skipping")
                    continue
                
                # Parse dates
                created_at = datetime.fromisoformat(note_data['created_at'])
                updated_at = datetime.fromisoformat(note_data['updated_at'])
                
                # Create note object
                note = Note(
                    id=note_data['id'],
                    title=note_data['title'],
                    content=note_data['content'],
                    type=NoteType(note_data['type']),
                    tags=note_data.get('tags', []),
                    created_at=created_at,
                    updated_at=updated_at,
                    references=note_data.get('references', []),
                    metadata=note_data.get('metadata', {})
                )
                
                # Add to cache and save
                kb._notes_cache[note.id] = note
                
                # Update tag index
                for tag in note.tags:
                    if tag not in kb._tags_index:
                        kb._tags_index[tag] = []
                    kb._tags_index[tag].append(note.id)
                
                # Save to disk
                kb._save_note(note)
                
                loaded_count += 1
                
            except Exception as e:
                print(f"⚠️ Failed to load note {note_data.get('id', 'unknown')}: {e}")
                continue
        
        print(f"✅ Loaded {loaded_count} sample notes into knowledge base")
        return loaded_count
        
    except FileNotFoundError:
        print(f"⚠️ Sample data file not found: {data_file}")
        return 0
    except Exception as e:
        print(f"❌ Error loading sample data: {e}")
        return 0