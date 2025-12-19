"""Data models for URL storage."""

from datetime import datetime
from typing import Optional


class ShortenedURL:
    """Model representing a shortened URL entry."""
    
    def __init__(self, original_url: str, short_id: str, created_at: Optional[datetime] = None):
        self.original_url = original_url
        self.short_id = short_id
        self.created_at = created_at or datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert model to dictionary."""
        return {
            "original_url": self.original_url,
            "short_id": self.short_id,
            "created_at": self.created_at.isoformat()
        }

