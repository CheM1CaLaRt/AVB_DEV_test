"""Application configuration using pydantic-settings."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database settings
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/urlshortener"
    
    # Short ID generation settings
    short_id_length: int = 6
    
    # Application settings
    app_title: str = "URL Shortening Service"
    app_version: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

