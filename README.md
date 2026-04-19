# Fal.ai Image Generation Service

## Quick Start

```bash
# Copy env file
cp .env.example .env

# Start all services
docker-compose up --build
```

API available at: http://localhost:8000
Health check: http://localhost:8000/health
API docs: http://localhost:8000/docs

## Architecture

Clean Architecture with 4 layers:
- **Domain** — entities, enums, interfaces (zero external deps)
- **Application** — use cases, DTOs
- **Infrastructure** — database, Redis, providers, worker
- **Presentation** — FastAPI routers, schemas, middleware

## Tech Stack

- FastAPI + Uvicorn
- PostgreSQL 16 + SQLAlchemy 2.0 (async)
- Redis 7 (rate limiting + task queue)
- ARQ (async worker)
- Prometheus metrics
- structlog (JSON logging)
- Docker + Docker Compose
