"""Data models for URL storage."""

from datetime import datetime
from typing import Optional
from sqlalchemy import Column, String, DateTime, Integer
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, ConfigDict
from app.database import Base


class ShortenedURLModel(Base):
    """SQLAlchemy model for shortened URLs table."""
    
    __tablename__ = "shortened_urls"
    
    id = Column(Integer, primary_key=True, index=True)
    short_id = Column(String, unique=True, index=True, nullable=False)
    original_url = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)


class ShortenedURL(BaseModel):
    """Pydantic model for shortened URL representation."""
    
    id: Optional[int] = Field(None, description="Database ID")
    short_id: str = Field(..., description="The shortened identifier")
    original_url: str = Field(..., description="The original URL")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp")
    
    model_config = ConfigDict(from_attributes=True)
    
    @classmethod
    def from_orm_model(cls, orm_model: ShortenedURLModel) -> "ShortenedURL":
        """Create Pydantic model from SQLAlchemy model."""
        return cls(
            id=orm_model.id,
            short_id=orm_model.short_id,
            original_url=orm_model.original_url,
            created_at=orm_model.created_at
        )
