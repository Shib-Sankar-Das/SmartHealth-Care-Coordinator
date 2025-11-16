"""
Session Management Service for SmartHealth Care Coordinator.

Handles session creation, management, and persistence for maintaining
conversation context across interactions.
"""

import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import json
from pathlib import Path

from utils.logger import setup_logger

logger = setup_logger(__name__)


@dataclass
class SessionData:
    """Data structure for a session."""
    
    session_id: str
    created_at: datetime
    last_accessed: datetime
    user_id: Optional[str] = None
    patient_context: Dict[str, Any] = field(default_factory=dict)
    conversation_history: List[Dict[str, str]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> dict:
        """Convert session data to dictionary."""
        return {
            "session_id": self.session_id,
            "created_at": self.created_at.isoformat(),
            "last_accessed": self.last_accessed.isoformat(),
            "user_id": self.user_id,
            "patient_context": self.patient_context,
            "conversation_history": self.conversation_history,
            "metadata": self.metadata
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "SessionData":
        """Create SessionData from dictionary."""
        return cls(
            session_id=data["session_id"],
            created_at=datetime.fromisoformat(data["created_at"]),
            last_accessed=datetime.fromisoformat(data["last_accessed"]),
            user_id=data.get("user_id"),
            patient_context=data.get("patient_context", {}),
            conversation_history=data.get("conversation_history", []),
            metadata=data.get("metadata", {})
        )


class SessionManager:
    """
    Manages agent sessions with in-memory storage and optional persistence.
    
    Features:
    - Session creation and lifecycle management
    - Conversation history tracking
    - Patient context persistence
    - Session timeout handling
    - Context compaction for long conversations
    """
    
    def __init__(
        self,
        storage_dir: str = "./data/sessions",
        timeout_minutes: int = 30,
        max_history: int = 50
    ):
        """
        Initialize the session manager.
        
        Args:
            storage_dir: Directory for persisting sessions
            timeout_minutes: Session timeout in minutes
            max_history: Maximum conversation history entries
        """
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        
        self.timeout_minutes = timeout_minutes
        self.max_history = max_history
        
        # In-memory session storage
        self.sessions: Dict[str, SessionData] = {}
        
        logger.info(f"SessionManager initialized with storage at {self.storage_dir}")
    
    def create_session(
        self,
        user_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Create a new session.
        
        Args:
            user_id: Optional user/provider ID
            metadata: Optional session metadata
        
        Returns:
            Session ID
        """
        session_id = str(uuid.uuid4())
        now = datetime.utcnow()
        
        session = SessionData(
            session_id=session_id,
            created_at=now,
            last_accessed=now,
            user_id=user_id,
            metadata=metadata or {}
        )
        
        self.sessions[session_id] = session
        logger.info(f"Created session {session_id} for user {user_id}")
        
        return session_id
    
    def get_session(self, session_id: str) -> Optional[SessionData]:
        """
        Get a session by ID.
        
        Args:
            session_id: Session ID
        
        Returns:
            SessionData or None if not found/expired
        """
        session = self.sessions.get(session_id)
        
        if not session:
            # Try loading from disk
            session = self._load_session(session_id)
            if session:
                self.sessions[session_id] = session
        
        if session:
            # Check if expired
            if self._is_expired(session):
                logger.warning(f"Session {session_id} has expired")
                self.delete_session(session_id)
                return None
            
            # Update last accessed
            session.last_accessed = datetime.utcnow()
        
        return session
    
    def add_to_history(
        self,
        session_id: str,
        role: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Add a message to conversation history.
        
        Args:
            session_id: Session ID
            role: Message role (user, agent, system)
            content: Message content
            metadata: Optional message metadata
        
        Returns:
            True if successful
        """
        session = self.get_session(session_id)
        if not session:
            logger.error(f"Session {session_id} not found")
            return False
        
        message = {
            "timestamp": datetime.utcnow().isoformat(),
            "role": role,
            "content": content,
            "metadata": metadata or {}
        }
        
        session.conversation_history.append(message)
        
        # Apply context compaction if needed
        if len(session.conversation_history) > self.max_history:
            self._compact_history(session)
        
        return True
    
    def update_patient_context(
        self,
        session_id: str,
        context: Dict[str, Any]
    ) -> bool:
        """
        Update patient context in session.
        
        Args:
            session_id: Session ID
            context: Patient context data
        
        Returns:
            True if successful
        """
        session = self.get_session(session_id)
        if not session:
            return False
        
        session.patient_context.update(context)
        logger.info(f"Updated patient context for session {session_id}")
        return True
    
    def get_conversation_history(
        self,
        session_id: str,
        limit: Optional[int] = None
    ) -> List[Dict[str, str]]:
        """
        Get conversation history for a session.
        
        Args:
            session_id: Session ID
            limit: Optional limit on number of messages
        
        Returns:
            List of conversation messages
        """
        session = self.get_session(session_id)
        if not session:
            return []
        
        history = session.conversation_history
        if limit:
            history = history[-limit:]
        
        return history
    
    def save_session(self, session_id: str) -> bool:
        """
        Persist session to disk.
        
        Args:
            session_id: Session ID
        
        Returns:
            True if successful
        """
        session = self.sessions.get(session_id)
        if not session:
            return False
        
        try:
            file_path = self.storage_dir / f"{session_id}.json"
            with open(file_path, 'w') as f:
                json.dump(session.to_dict(), f, indent=2)
            
            logger.info(f"Saved session {session_id} to disk")
            return True
        
        except Exception as e:
            logger.error(f"Failed to save session {session_id}: {e}")
            return False
    
    def delete_session(self, session_id: str) -> bool:
        """
        Delete a session.
        
        Args:
            session_id: Session ID
        
        Returns:
            True if successful
        """
        # Remove from memory
        if session_id in self.sessions:
            del self.sessions[session_id]
        
        # Remove from disk
        file_path = self.storage_dir / f"{session_id}.json"
        if file_path.exists():
            file_path.unlink()
        
        logger.info(f"Deleted session {session_id}")
        return True
    
    def cleanup_expired_sessions(self) -> int:
        """
        Clean up expired sessions.
        
        Returns:
            Number of sessions cleaned up
        """
        expired = []
        for session_id, session in self.sessions.items():
            if self._is_expired(session):
                expired.append(session_id)
        
        for session_id in expired:
            self.delete_session(session_id)
        
        logger.info(f"Cleaned up {len(expired)} expired sessions")
        return len(expired)
    
    def _is_expired(self, session: SessionData) -> bool:
        """Check if a session has expired."""
        timeout = timedelta(minutes=self.timeout_minutes)
        return datetime.utcnow() - session.last_accessed > timeout
    
    def _compact_history(self, session: SessionData):
        """
        Compact conversation history using summarization.
        
        This keeps recent messages and summarizes older ones.
        """
        # Keep last 20 messages as-is
        recent_messages = session.conversation_history[-20:]
        old_messages = session.conversation_history[:-20]
        
        # Create summary of old messages
        if old_messages:
            summary = {
                "timestamp": datetime.utcnow().isoformat(),
                "role": "system",
                "content": f"[Summarized {len(old_messages)} earlier messages]",
                "metadata": {"compacted": True}
            }
            session.conversation_history = [summary] + recent_messages
        
        logger.info(f"Compacted history for session {session.session_id}")
    
    def _load_session(self, session_id: str) -> Optional[SessionData]:
        """Load a session from disk."""
        try:
            file_path = self.storage_dir / f"{session_id}.json"
            if not file_path.exists():
                return None
            
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            return SessionData.from_dict(data)
        
        except Exception as e:
            logger.error(f"Failed to load session {session_id}: {e}")
            return None
