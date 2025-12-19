"""Pydantic schemas for request/response validation."""

from pydantic import BaseModel, HttpUrl, Field


class URLRequest(BaseModel):
    """Request schema for creating a shortened URL."""
    url: HttpUrl = Field(..., description="The URL to shorten")


class URLResponse(BaseModel):
    """Response schema for shortened URL creation."""
    short_id: str = Field(..., description="The shortened identifier for the URL")

