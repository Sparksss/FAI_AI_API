"""ARQ task definitions — stubs for STEP 3/4."""

from arq.connections import RedisSettings

from app.config import get_settings

settings = get_settings()

# Parse Redis URL
_url = settings.redis_url.replace("redis://", "").split("/")
_host_port = _url[0].split(":")
_host = _host_port[0]
_port = int(_host_port[1]) if len(_host_port) > 1 else 6379
_database = int(_url[1]) if len(_url) > 1 else 0


async def process_generation_task(ctx: dict, task_id: str) -> None:
    """Process an image generation task (implemented in STEP 3/4)."""
    pass


async def deliver_webhook(ctx: dict, task_id: str, attempt: int) -> None:
    """Deliver a webhook notification (implemented in STEP 5)."""
    pass


class WorkerSettings:
    """ARQ worker configuration."""

    functions = [process_generation_task, deliver_webhook]
    redis_settings = RedisSettings(host=_host, port=_port, database=_database)
    max_jobs = 5
    job_timeout = 120
