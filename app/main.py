"""FastAPI application for URL shortening service."""

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from app.schemas import URLRequest, URLResponse
from app.services import url_shortener

app = FastAPI(
    title="URL Shortening Service",
    description="A simple URL shortening service built with FastAPI",
    version="1.0.0"
)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "URL Shortening Service",
        "version": "1.0.0",
        "endpoints": {
            "POST /": "Create a shortened URL",
            "GET /{short_id}": "Redirect to original URL"
        }
    }


@app.post("/", response_model=URLResponse, status_code=status.HTTP_201_CREATED)
async def create_short_url(request: URLRequest) -> URLResponse:
    """
    Create a shortened URL.
    
    Accepts a URL and returns a shortened identifier that can be used
    to redirect to the original URL.
    
    Args:
        request: URLRequest containing the URL to shorten
        
    Returns:
        URLResponse with the generated short_id
        
    Raises:
        HTTPException: If URL validation fails or creation fails
    """
    try:
        shortened_url = await url_shortener.create_short_url(request.url)
        return URLResponse(short_id=shortened_url.short_id)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create shortened URL: {str(e)}"
        )


@app.get("/{short_id}")
async def redirect_to_url(short_id: str) -> RedirectResponse:
    """
    Redirect to the original URL using the short identifier.
    
    Args:
        short_id: The shortened identifier
        
    Returns:
        RedirectResponse with 307 status code and Location header
        
    Raises:
        HTTPException: 404 if the short_id does not exist
    """
    original_url = await url_shortener.get_original_url(short_id)
    
    if original_url is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Short ID '{short_id}' not found"
        )
    
    return RedirectResponse(
        url=original_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT
    )

