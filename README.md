# URL Shortening Service

A simple, asynchronous URL shortening service built with FastAPI with PostgreSQL database support.

## Features

- ✅ Create shortened URLs via REST API
- ✅ Redirect to original URLs using short identifiers
- ✅ PostgreSQL database for persistent storage
- ✅ Asynchronous implementation for better performance
- ✅ URL validation using Pydantic
- ✅ Clean, extensible architecture
- ✅ Proper HTTP status codes (201, 307, 404)
- ✅ Configuration via environment variables
- ✅ Docker support with docker-compose
- ✅ Error handling for edge cases

## Requirements

- Python 3.10 or higher
- PostgreSQL 12+ (or use Docker)
- pip (Python package manager)

## Quick Start with Docker (Recommended)

The easiest way to run the service is using Docker Compose:

```bash
# Clone the repository
git clone <repository-url>
cd AVB_DEV_test

# Start the services (PostgreSQL + FastAPI)
docker-compose up -d

# Check logs
docker-compose logs -f web

# Stop the services
docker-compose down
```

The service will be available at:
- **API**: http://localhost:8000
- **Interactive API Documentation (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Documentation (ReDoc)**: http://localhost:8000/redoc

## Manual Installation

### 1. Setup PostgreSQL Database

Create a PostgreSQL database:

```bash
# Using PostgreSQL client
createdb urlshortener

# Or using psql
psql -U postgres
CREATE DATABASE urlshortener;
```

### 2. Install Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root (optional, defaults are provided):

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/urlshortener
SHORT_ID_LENGTH=6
APP_TITLE=URL Shortening Service
APP_VERSION=1.0.0
```

### 4. Run the Service

```bash
uvicorn app.main:app --reload
```

The service will automatically create the required database tables on startup.

## API Endpoints

### Create a Shortened URL

**POST** `/`

Creates a shortened URL and returns a unique identifier.

**Request:**
```json
{
  "url": "https://example.com/some/long/path"
}
```

**Response (201 Created):**
```json
{
  "short_id": "abc123"
}
```

**Example using curl:**
```bash
curl -X POST "http://localhost:8000/" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/some/long/path"}'
```

### Redirect to Original URL

**GET** `/{short_id}`

Redirects to the original URL using the short identifier.

**Response:**
- **307 Temporary Redirect**: Redirects to the original URL
- **404 Not Found**: If the short_id does not exist

**Example:**
```bash
curl -L "http://localhost:8000/abc123"
```

Or simply open in a browser: `http://localhost:8000/abc123`

## Project Structure

```
AVB_DEV_test/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and route handlers
│   ├── config.py        # Configuration using pydantic-settings
│   ├── database.py      # Database connection and session management
│   ├── models.py        # SQLAlchemy and Pydantic models
│   ├── schemas.py       # Pydantic schemas for request/response validation
│   └── services.py      # Business logic and URL shortening service
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image configuration
├── docker-compose.yml   # Docker Compose configuration
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## Architecture Decisions

### Storage
- **PostgreSQL Database**: Persistent storage using SQLAlchemy async
- **Models**: SQLAlchemy ORM models with Pydantic models for serialization
- **Migrations**: Tables are automatically created on startup (for production, use Alembic)

### Short ID Generation
- Uses cryptographically secure random generation (`secrets.token_bytes`)
- Base62 encoding (0-9, a-z, A-Z) for URL-friendly identifiers
- Configurable length via `SHORT_ID_LENGTH` environment variable (default: 6)
- Collision detection ensures uniqueness (up to 100 attempts)

### Error Handling
- Proper HTTP status codes (201, 307, 404, 500)
- Descriptive error messages
- Pydantic validation for URL format
- No generic exception catching - FastAPI handles validation errors automatically
- Database errors are propagated properly

### Configuration
- Uses `pydantic-settings` for configuration management
- Settings loaded from environment variables with sensible defaults
- Supports `.env` file for local development

### Async Implementation
- All endpoints use `async/await` for better performance
- Async SQLAlchemy for non-blocking database operations
- FastAPI dependency injection for database sessions

### Docker
- Multi-container setup with docker-compose
- PostgreSQL service with health checks
- Volume persistence for database data
- Hot-reload enabled for development

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql+asyncpg://postgres:postgres@localhost:5432/urlshortener` |
| `SHORT_ID_LENGTH` | Length of generated short IDs | `6` |
| `APP_TITLE` | Application title | `URL Shortening Service` |
| `APP_VERSION` | Application version | `1.0.0` |

## Testing

You can test the API using the interactive Swagger UI at http://localhost:8000/docs or using curl commands:

1. **Create a shortened URL:**
   ```bash
   curl -X POST "http://localhost:8000/" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://www.google.com"}'
   ```

2. **Use the returned short_id to redirect:**
   ```bash
   curl -L "http://localhost:8000/<short_id>"
   ```

## Docker Commands

```bash
# Build and start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Stop and remove volumes (clears database)
docker-compose down -v

# Rebuild after code changes
docker-compose up -d --build
```

## Development

For local development without Docker:

1. Start PostgreSQL locally
2. Set `DATABASE_URL` environment variable
3. Run `uvicorn app.main:app --reload`

The application will automatically create database tables on startup.

## Production Considerations

For production deployment, consider:

- [ ] Database migrations using Alembic
- [ ] Connection pooling configuration
- [ ] Environment-specific configuration files
- [ ] Logging configuration
- [ ] Health check endpoints
- [ ] Rate limiting
- [ ] Caching layer (Redis) for frequently accessed URLs
- [ ] Monitoring and metrics
- [ ] SSL/TLS termination
- [ ] URL expiration/TTL support
- [ ] Analytics (click tracking, timestamps)
- [ ] Custom short IDs
- [ ] Authentication/authorization

## License

See LICENSE file for details.
