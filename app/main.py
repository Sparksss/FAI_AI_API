"""FastAPI application factory."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import get_settings
from app.infrastructure.database.session import engine
from app.infrastructure.logging.setup import setup_logging
from app.presentation.routers import balance, generation, health, metrics


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup / shutdown lifecycle."""
    settings = get_settings()
    setup_logging(settings)

    # Import models so Alembic / SQLAlchemy knows about them
    import app.infrastructure.database.models  # noqa: F401

    yield

    # Cleanup
    await engine.dispose()


def create_app() -> FastAPI:
    """Build and return the FastAPI application."""
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        description="Async AI image generation service with Fal.ai integration",
        version="1.0.0",
        debug=settings.app_debug,
        lifespan=lifespan,
    )

    # ── Routers ──────────────────────────────────────────
    app.include_router(health.router)
    app.include_router(metrics.router)
    app.include_router(
        generation.router,
        prefix="/api/v1",
        tags=["Generation"],
    )
    app.include_router(
        balance.router,
        prefix="/api/v1",
        tags=["Balance"],
    )

    return app
