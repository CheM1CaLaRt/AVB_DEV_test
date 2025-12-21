"""Business logic for URL shortening service."""

import string
import secrets
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import ShortenedURLModel, ShortenedURL
from app.config import settings
from app.database import AsyncSessionLocal


class URLShortenerService:
    """Service for managing URL shortening operations."""
    
    # Characters for base62 encoding (0-9, a-z, A-Z)
    BASE62_CHARS = string.digits + string.ascii_lowercase + string.ascii_uppercase
    
    def __init__(self):
        self.short_id_length = settings.short_id_length
    
    def generate_short_id(self) -> str:
        """
        Generate a unique short identifier.
        Uses cryptographically secure random generation with base62 encoding.
        """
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
        short_id = short_id[:self.short_id_length].rjust(self.short_id_length, self.BASE62_CHARS[0])
        return short_id
    
    async def create_short_url(self, original_url: str, session: AsyncSession) -> ShortenedURL:
        """
        Create a shortened URL entry.
        
        Args:
            original_url: The original URL to shorten
            session: Database session
            
        Returns:
            ShortenedURL object with the generated short_id
            
        Raises:
            RuntimeError: If unable to generate unique short_id after multiple attempts
        """
        max_attempts = 100
        for attempt in range(max_attempts):
            short_id = self.generate_short_id()
            
            # Check if short_id already exists
            stmt = select(ShortenedURLModel).where(ShortenedURLModel.short_id == short_id)
            result = await session.execute(stmt)
            existing = result.scalar_one_or_none()
            
            if existing is None:
                # Create new entry
                new_url = ShortenedURLModel(
                    short_id=short_id,
                    original_url=str(original_url)
                )
                session.add(new_url)
                await session.flush()
                await session.refresh(new_url)
                return ShortenedURL.from_orm_model(new_url)
        
        raise RuntimeError(f"Unable to generate unique short_id after {max_attempts} attempts")
    
    async def get_original_url(self, short_id: str, session: AsyncSession) -> Optional[str]:
        """
        Retrieve the original URL for a given short_id.
        
        Args:
            short_id: The shortened identifier
            session: Database session
            
        Returns:
            The original URL if found, None otherwise
        """
        stmt = select(ShortenedURLModel).where(ShortenedURLModel.short_id == short_id)
        result = await session.execute(stmt)
        shortened_url = result.scalar_one_or_none()
        
        if shortened_url:
            return shortened_url.original_url
        return None
    
    async def url_exists(self, short_id: str, session: AsyncSession) -> bool:
        """Check if a short_id exists in storage."""
        stmt = select(ShortenedURLModel).where(ShortenedURLModel.short_id == short_id)
        result = await session.execute(stmt)
        return result.scalar_one_or_none() is not None


# Global service instance
url_shortener = URLShortenerService()
