"""Business logic for URL shortening service."""

import string
import secrets
from typing import Dict, Optional
from app.models import ShortenedURL


class URLShortenerService:
    """Service for managing URL shortening operations."""
    
    # Characters for base62 encoding (0-9, a-z, A-Z)
    BASE62_CHARS = string.digits + string.ascii_lowercase + string.ascii_uppercase
    SHORT_ID_LENGTH = 6  # Configurable length for short IDs
    
    def __init__(self):
        # In-memory storage: short_id -> ShortenedURL
        # In production, this would be replaced with a database
        self._storage: Dict[str, ShortenedURL] = {}
    
    def generate_short_id(self) -> str:
        """
        Generate a unique short identifier.
        Uses cryptographically secure random generation with base62 encoding.
        """
        while True:
            # Generate random bytes and convert to base62
            random_bytes = secrets.token_bytes(4)
            number = int.from_bytes(random_bytes, 'big')
            
            # Convert to base62
            if number == 0:
                short_id = self.BASE62_CHARS[0]
            else:
                short_id = ""
                while number > 0:
                    short_id = self.BASE62_CHARS[number % 62] + short_id
                    number //= 62
            
            # Pad or truncate to desired length
            short_id = short_id[:self.SHORT_ID_LENGTH].rjust(self.SHORT_ID_LENGTH, self.BASE62_CHARS[0])
            
            # Ensure uniqueness
            if short_id not in self._storage:
                return short_id
    
    async def create_short_url(self, original_url: str) -> ShortenedURL:
        """
        Create a shortened URL entry.
        
        Args:
            original_url: The original URL to shorten
            
        Returns:
            ShortenedURL object with the generated short_id
        """
        short_id = self.generate_short_id()
        shortened_url = ShortenedURL(
            original_url=str(original_url),
            short_id=short_id
        )
        self._storage[short_id] = shortened_url
        return shortened_url
    
    async def get_original_url(self, short_id: str) -> Optional[str]:
        """
        Retrieve the original URL for a given short_id.
        
        Args:
            short_id: The shortened identifier
            
        Returns:
            The original URL if found, None otherwise
        """
        shortened_url = self._storage.get(short_id)
        if shortened_url:
            return shortened_url.original_url
        return None
    
    async def url_exists(self, short_id: str) -> bool:
        """Check if a short_id exists in storage."""
        return short_id in self._storage


# Global service instance
url_shortener = URLShortenerService()

