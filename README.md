# FastAPI Starter

Minimal FastAPI starter template with:

- App factory-style entrypoint in `app/main.py`
- Request ID and timing middleware
- Centralized settings via `pydantic-settings`
- Basic structured logging to stdout
- A simple service/dependency pattern
- A health check endpoint

## Requirements

- Python 3.11+
- `uv` for dependency management and running commands

## Getting Started

Install dependencies:

```bash
uv sync
```

Run the API locally:

```bash
uv run uvicorn app.main:app --reload
```

The app will be available at `http://127.0.0.1:8000`.

## Available Endpoints

- `GET /health/` returns a basic health response
- `GET /docs` opens the Swagger UI
- `GET /redoc` opens the ReDoc documentation

Example health response:

```json
{
  "status": "ok",
  "service": "fastapi-starter"
}
```

## Configuration

Application settings are defined in `app/core/config.py` and can be overridden with environment variables or a local `.env` file.

Current settings:

- `APP_NAME` default: `FastAPI Starter`
- `DEBUG` default: `true`
- `VERSION` default: `0.1.0`

Example `.env`:

```env
APP_NAME=My API
DEBUG=false
VERSION=0.1.0
```

## Project Structure

```text
app/
├── api/
│   ├── router.py          # Registers API routes
│   └── v1/health.py       # Health endpoint
├── core/
│   ├── config.py          # Settings management
│   ├── dependencies.py    # Dependency providers
│   ├── logging.py         # Logging setup
│   └── middleware.py      # Request middleware
├── services/
│   └── health_service.py  # Health check logic
└── main.py                # FastAPI application entrypoint
```

## Middleware

The default middleware adds:

- `X-Request-ID` to each response
- `X-Process-Time` with request duration in seconds

It also logs each request using the configured logger.

## Extending the Template

Typical next steps:

1. Add new routers under `app/api/`.
2. Add business logic under `app/services/`.
3. Add repositories, schemas, and models as the app grows.
4. Expand `app/core/dependencies.py` to wire services cleanly.

## Notes

- The health endpoint is implemented in `app/api/v1/health.py`.
