"""Pydantic response schemas."""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class TaskResponse(BaseModel):
    """Response for task status queries."""

    task_id: UUID
    status: str
    prompt: str
    parameters: dict
    result_url: str | None = None
    error_message: str | None = None
    cost: float | None = None
    provider_used: str | None = None
    created_at: datetime
    completed_at: datetime | None = None


class TaskCreatedResponse(BaseModel):
    """Response after submitting a generation task."""

    task_id: UUID
    status: str
    created_at: datetime
    message: str = "Task submitted successfully"


class BalanceResponse(BaseModel):
    """Current balance response."""

    user_id: UUID
    balance: float


class TopUpResponse(BaseModel):
    """Response after a successful top-up."""

    transaction_id: UUID
    new_balance: float
    message: str = "Balance topped up successfully"


class ErrorResponse(BaseModel):
    """Standard error response."""

    error: str
    detail: str | None = None


class HealthResponse(BaseModel):
    """Health check response."""

    status: str
    postgres: str
    redis: str
    version: str = "1.0.0"
