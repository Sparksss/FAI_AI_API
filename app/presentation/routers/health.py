"""Health check router."""

from fastapi import APIRouter
from sqlalchemy import text

from app.infrastructure.database.session import async_session_factory
from app.infrastructure.redis.client import get_redis
from app.presentation.schemas.responses import HealthResponse

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Check connectivity to Postgres and Redis."""
    pg_status = "unhealthy"
    redis_status = "unhealthy"

    # Postgres
    try:
        async with async_session_factory() as session:
            await session.execute(text("SELECT 1"))
        pg_status = "healthy"
    except Exception:
        pass

    # Redis
    try:
        redis = await get_redis()
        await redis.ping()
        redis_status = "healthy"
        await redis.aclose()
    except Exception:
        pass

    overall = "healthy" if pg_status == "healthy" and redis_status == "healthy" else "unhealthy"

    return HealthResponse(status=overall, postgres=pg_status, redis=redis_status)
