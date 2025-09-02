# 📋 Data Models - Personal Knowledge Assistant
# Defines all data structures used throughout the application

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

# ═══════════════════════════════════════════════════════════════
# 📝 NOTE MODELS
# ═══════════════════════════════════════════════════════════════

class NoteType(str, Enum):
    """Types of notes that can be stored"""
    CONCEPT = "concept"        # Conceptual knowledge
    REFERENCE = "reference"     # Reference material
    IDEA = "idea"              # Ideas and brainstorming
    TUTORIAL = "tutorial"       # How-to guides
    RESEARCH = "research"       # Research notes
    MEETING = "meeting"         # Meeting notes
    PERSONAL = "personal"       # Personal thoughts

class Note(BaseModel):
    """
    Core data model for a knowledge note
    
    This model represents a single piece of knowledge in the system.
    Each note can have multiple tags, references, and metadata.
    """
    id: str = Field(..., description="Unique identifier for the note")
    title: str = Field(..., description="Title of the note", min_length=1, max_length=200)
    content: str = Field(..., description="Main content of the note")
    type: NoteType = Field(NoteType.CONCEPT, description="Type of note")
    tags: List[str] = Field(default_factory=list, description="Tags for categorization")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")
    references: List[str] = Field(default_factory=list, description="Related references or links")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")

    # Pydantic v2 compatible configuration
    model_config = {
        "arbitrary_types_allowed": True
    }

# ═══════════════════════════════════════════════════════════════
# 🔍 SEARCH MODELS
# ═══════════════════════════════════════════════════════════════

class SearchQuery(BaseModel):
    """
    Model for search queries
    
    Supports different search strategies and filters
    """
    query: str = Field(..., description="Search query string")
    tags: Optional[List[str]] = Field(None, description="Filter by tags")
    type: Optional[NoteType] = Field(None, description="Filter by note type")
    date_from: Optional[datetime] = Field(None, description="Filter by date range start")
    date_to: Optional[datetime] = Field(None, description="Filter by date range end")
    limit: int = Field(10, description="Maximum results to return", ge=1, le=100)

class SearchResult(BaseModel):
    """
    Model for search results
    
    Contains the matching notes and relevance scores
    """
    notes: List[Note] = Field(..., description="Matching notes")
    total: int = Field(..., description="Total number of matches")
    query: SearchQuery = Field(..., description="Original query")
    scores: Dict[str, float] = Field(default_factory=dict, description="Relevance scores per note")

# ═══════════════════════════════════════════════════════════════
# 📚 STUDY PLAN MODELS
# ═══════════════════════════════════════════════════════════════

class StudyPlanItem(BaseModel):
    """
    Single item in a study plan
    
    Represents one learning objective or task
    """
    order: int = Field(..., description="Order in the plan")
    title: str = Field(..., description="Item title")
    description: str = Field(..., description="What to study")
    resources: List[str] = Field(default_factory=list, description="Related note IDs")
    estimated_time: int = Field(..., description="Estimated time in minutes")
    completed: bool = Field(False, description="Completion status")

class StudyPlan(BaseModel):
    """
    Complete study plan model
    
    Contains a structured learning path for a topic
    """
    id: str = Field(..., description="Unique plan identifier")
    topic: str = Field(..., description="Main topic of study")
    description: str = Field(..., description="Plan description")
    items: List[StudyPlanItem] = Field(..., description="Study plan items")
    total_time: int = Field(..., description="Total estimated time in minutes")
    created_at: datetime = Field(default_factory=datetime.now)
    user_id: str = Field(..., description="User who requested the plan")

# ═══════════════════════════════════════════════════════════════
# 🎯 PROMPT CONFIGURATION MODELS
# ═══════════════════════════════════════════════════════════════

class PromptContext(BaseModel):
    """
    Context for prompt generation
    
    Provides additional context for generating prompts
    """
    topic: str = Field(..., description="Main topic")
    style: str = Field("balanced", description="Writing style: technical, simple, balanced")
    length: str = Field("medium", description="Output length: short, medium, long")
    audience: str = Field("general", description="Target audience")
    notes: List[Note] = Field(default_factory=list, description="Related notes for context")

# ═══════════════════════════════════════════════════════════════
# 🎲 SAMPLING CONFIGURATION MODELS
# ═══════════════════════════════════════════════════════════════

class SamplingMode(str, Enum):
    """Available sampling modes for text generation"""
    CREATIVE = "creative"       # High temperature, more creative
    BALANCED = "balanced"       # Medium temperature, balanced
    PRECISE = "precise"         # Low temperature, factual
    DETERMINISTIC = "deterministic"  # Zero temperature, consistent

class SamplingConfig(BaseModel):
    """
    Configuration for text generation sampling
    
    Controls how the LLM generates text
    """
    mode: SamplingMode = Field(SamplingMode.BALANCED, description="Sampling mode")
    temperature: float = Field(0.7, description="Temperature for randomness", ge=0.0, le=2.0)
    max_tokens: int = Field(500, description="Maximum tokens to generate", ge=1, le=4000)
    top_p: float = Field(0.9, description="Nucleus sampling parameter", ge=0.0, le=1.0)
    frequency_penalty: float = Field(0.1, description="Penalty for token frequency", ge=-2.0, le=2.0)

# ═══════════════════════════════════════════════════════════════
# 🔄 SESSION MODELS
# ═══════════════════════════════════════════════════════════════

class SessionState(BaseModel):
    """
    State of an interactive session
    
    Tracks the conversation state for two-way communication
    """
    user_id: str = Field(..., description="User identifier")
    current_step: str = Field("initial", description="Current conversation step")
    context: Dict[str, Any] = Field(default_factory=dict, description="Session context")
    history: List[Dict[str, str]] = Field(default_factory=list, description="Conversation history")
    active_plan: Optional[StudyPlan] = Field(None, description="Active study plan")
    last_search: Optional[SearchQuery] = Field(None, description="Last search query")

# ═══════════════════════════════════════════════════════════════
# 🌐 EXTERNAL API MODELS
# ═══════════════════════════════════════════════════════════════

class WikipediaResult(BaseModel):
    """
    Result from Wikipedia API
    
    Structured data from Wikipedia searches
    """
    title: str = Field(..., description="Article title")
    summary: str = Field(..., description="Article summary")
    url: str = Field(..., description="Full article URL")
    categories: List[str] = Field(default_factory=list, description="Article categories")

class ArxivPaper(BaseModel):
    """
    Academic paper from ArXiv API
    
    Structured data for academic papers
    """
    title: str = Field(..., description="Paper title")
    authors: List[str] = Field(..., description="Paper authors")
    abstract: str = Field(..., description="Paper abstract")
    pdf_url: str = Field(..., description="PDF download URL")
    published: datetime = Field(..., description="Publication date")
    categories: List[str] = Field(default_factory=list, description="Paper categories")

class ExternalEnrichment(BaseModel):
    """
    Enrichment data from external sources
    
    Combines data from multiple external APIs
    """
    wikipedia: Optional[WikipediaResult] = Field(None, description="Wikipedia data")
    arxiv: List[ArxivPaper] = Field(default_factory=list, description="Related papers")
    news: List[Dict[str, str]] = Field(default_factory=list, description="Related news")

# ═══════════════════════════════════════════════════════════════
# 📊 ANALYTICS MODELS
# ═══════════════════════════════════════════════════════════════

class KnowledgeStats(BaseModel):
    """
    Statistics about the knowledge base
    
    Provides insights into the stored knowledge
    """
    total_notes: int = Field(..., description="Total number of notes")
    notes_by_type: Dict[str, int] = Field(..., description="Count by note type")
    top_tags: List[tuple[str, int]] = Field(..., description="Most used tags with counts")
    recent_notes: List[Note] = Field(..., description="Recently added notes")
    last_updated: datetime = Field(default_factory=datetime.now, description="Stats update time")