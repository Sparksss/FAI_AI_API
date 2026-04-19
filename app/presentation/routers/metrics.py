"""Prometheus metrics router — stub for STEP 5."""

from fastapi import APIRouter
from fastapi.responses import PlainTextResponse

router = APIRouter(tags=["Metrics"])


@router.get("/metrics", response_class=PlainTextResponse)
async def metrics() -> str:
    """Expose Prometheus metrics (implemented in STEP 5)."""
    return "# Prometheus metrics will be exposed here\n"
