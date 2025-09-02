# 🗂️ Session Manager - Multi-User Session Management
# Handles user sessions, state persistence, and conversation tracking

from typing import Dict, Any, Optional
from datetime import datetime, timedelta
from .data_models import SessionState

class SessionManager:
    """
    Centralized session management for multi-user interactions
    
    Manages user sessions, conversation state, and automatic cleanup.
    In production, this would use Redis or a database for persistence.
    
    Architecture Note:
    Session management is crucial for two-way communication as it
    maintains context across multiple interactions with each user.
    """
    
    def __init__(self, cleanup_interval: int = 3600):
        """
        Initialize session manager
        
        Args:
            cleanup_interval: Session cleanup interval in seconds (default: 1 hour)
        """
        self.sessions: Dict[str, SessionState] = {}
        self.cleanup_interval = cleanup_interval
        self.last_cleanup = datetime.now()
    
    def get_session(self, user_id: str) -> SessionState:
        """
        Get or create user session
        
        Args:
            user_id: Unique user identifier
            
        Returns:
            User's session state
        """
        if user_id not in self.sessions:
            self.sessions[user_id] = SessionState(
                user_id=user_id,
                current_step="initial",
                context={},
                history=[]
            )
        
        # Auto-cleanup if needed
        self._cleanup_if_needed()
        
        return self.sessions[user_id]
    
    def update_session(self, user_id: str, **updates) -> SessionState:
        """
        Update session data
        
        Args:
            user_id: User identifier
            **updates: Fields to update
            
        Returns:
            Updated session state
        """
        session = self.get_session(user_id)
        
        for key, value in updates.items():
            if hasattr(session, key):
                setattr(session, key, value)
            else:
                session.context[key] = value
        
        return session
    
    def clear_session(self, user_id: str) -> bool:
        """
        Clear a user's session
        
        Args:
            user_id: User to clear
            
        Returns:
            True if session was cleared, False if not found
        """
        if user_id in self.sessions:
            del self.sessions[user_id]
            return True
        return False
    
    def add_to_history(self, user_id: str, role: str, content: str):
        """
        Add message to conversation history
        
        Args:
            user_id: User identifier
            role: Message role (user, assistant, system)
            content: Message content
        """
        session = self.get_session(user_id)
        session.history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep last 50 messages to prevent memory bloat
        if len(session.history) > 50:
            session.history = session.history[-50:]
    
    def get_active_sessions(self) -> Dict[str, Dict[str, Any]]:
        """
        Get summary of all active sessions
        
        Returns:
            Dictionary of active sessions with metadata
        """
        active = {}
        for user_id, session in self.sessions.items():
            active[user_id] = {
                "current_step": session.current_step,
                "message_count": len(session.history),
                "has_active_plan": session.active_plan is not None,
                "context_keys": list(session.context.keys())
            }
        
        return active
    
    def _cleanup_if_needed(self):
        """
        Clean up old sessions if interval has passed
        """
        now = datetime.now()
        if (now - self.last_cleanup).total_seconds() > self.cleanup_interval:
            self._cleanup_old_sessions()
            self.last_cleanup = now
    
    def _cleanup_old_sessions(self):
        """
        Remove sessions that haven't been active recently
        """
        cutoff_time = datetime.now() - timedelta(hours=24)  # 24 hour timeout
        
        inactive_users = []
        for user_id, session in self.sessions.items():
            # Check last activity (last message in history)
            if session.history:
                last_message_time = datetime.fromisoformat(session.history[-1]["timestamp"])
                if last_message_time < cutoff_time:
                    inactive_users.append(user_id)
            else:
                # No history means very old session
                inactive_users.append(user_id)
        
        # Remove inactive sessions
        for user_id in inactive_users:
            del self.sessions[user_id]
        
        if inactive_users:
            print(f"🧹 Cleaned up {len(inactive_users)} inactive sessions")

# Global session manager instance
session_manager = SessionManager()