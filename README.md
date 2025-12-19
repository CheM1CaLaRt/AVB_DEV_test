# URL Shortening Service

A simple, asynchronous URL shortening service built with FastAPI.

## Features

- ✅ Create shortened URLs via REST API
- ✅ Redirect to original URLs using short identifiers
- ✅ Asynchronous implementation for better performance
- ✅ URL validation using Pydantic
- ✅ Clean, extensible architecture
- ✅ Proper HTTP status codes (201, 307, 404)
- ✅ Error handling for edge cases

## Requirements

- Python 3.10 or higher
- pip (Python package manager)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd AVB_DEV_test
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Service

Start the FastAPI server using uvicorn:

```bash
uvicorn app.main:app --reload
```

The service will be available at:
- **API**: http://localhost:8000
- **Interactive API Documentation (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Documentation (ReDoc)**: http://localhost:8000/redoc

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
│   ├── models.py        # Data models
│   ├── schemas.py       # Pydantic schemas for validation
│   └── services.py      # Business logic and URL shortening service
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## Architecture Decisions

### Storage
- **Current**: In-memory dictionary storage (for simplicity and easy testing)
- **Extensibility**: The `URLShortenerService` class can be easily extended to use a database (PostgreSQL, MongoDB, Redis, etc.) by replacing the `_storage` dictionary with database operations

### Short ID Generation
- Uses cryptographically secure random generation (`secrets.token_bytes`)
- Base62 encoding (0-9, a-z, A-Z) for URL-friendly identifiers
- Configurable length (default: 6 characters)
- Collision detection ensures uniqueness

### Error Handling
- Proper HTTP status codes (201, 307, 404, 500)
- Descriptive error messages
- Pydantic validation for URL format
- Exception handling for unexpected errors

### Async Implementation
- All endpoints use `async/await` for better performance
- Service methods are async-ready for future database integration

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

## Future Enhancements

Potential improvements for production use:

- [ ] Database persistence (PostgreSQL, MongoDB, or Redis)
- [ ] URL expiration/TTL support
- [ ] Analytics (click tracking, timestamps)
- [ ] Custom short IDs
- [ ] Rate limiting
- [ ] Authentication/authorization
- [ ] Bulk URL shortening
- [ ] URL preview/metadata
- [ ] QR code generation

## License

See LICENSE file for details.
