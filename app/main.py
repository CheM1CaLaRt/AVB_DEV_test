"""FastAPI application for URL shortening service."""

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas import URLRequest, URLResponse
from app.services import url_shortener
from app.config import settings
from app.database import init_db, close_db, get_db_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events."""
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db()


app = FastAPI(
    title=settings.app_title,
    description="A simple URL shortening service built with FastAPI",
    version=settings.app_version,
    lifespan=lifespan
)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": settings.app_title,
        "version": settings.app_version,
        "endpoints": {
            "POST /": "Create a shortened URL",
            "GET /{short_id}": "Redirect to original URL"
        }
    }


@app.post("/", response_model=URLResponse, status_code=status.HTTP_201_CREATED)
async def create_short_url(
    request: URLRequest,
    session: AsyncSession = Depends(get_db_session)
) -> URLResponse:
    """
    Create a shortened URL.
    
    Accepts a URL and returns a shortened identifier that can be used
    to redirect to the original URL.
    
    Args:
        request: URLRequest containing the URL to shorten
        session: Database session dependency
        
    Returns:
        URLResponse with the generated short_id
        
    Raises:
        HTTPException: If creation fails (e.g., unable to generate unique ID)
    """
    shortened_url = await url_shortener.create_short_url(request.url, session)
    return URLResponse(short_id=shortened_url.short_id)


@app.get("/{short_id}")
async def redirect_to_url(
    short_id: str,
    session: AsyncSession = Depends(get_db_session)
) -> RedirectResponse:
    """
    Redirect to the original URL using the short identifier.
    
    Args:
        short_id: The shortened identifier
        session: Database session dependency
        
    Returns:
        RedirectResponse with 307 status code and Location header
        
    Raises:
        HTTPException: 404 if the short_id does not exist
    """
    original_url = await url_shortener.get_original_url(short_id, session)
    
    if original_url is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Short ID '{short_id}' not found"
        )
    
    return RedirectResponse(
        url=original_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT
    )

