"""Redis connection management."""

from redis.asyncio import ConnectionPool, Redis

from app.config import get_settings

settings = get_settings()

pool = ConnectionPool.from_url(settings.redis_url, decode_responses=True)


async def get_redis() -> Redis:
    """Return a Redis client from the shared pool."""
    return Redis(connection_pool=pool)


async def close_redis() -> None:
    """Gracefully close the connection pool."""
    await pool.disconnect()
