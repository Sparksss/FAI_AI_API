"""Data Transfer Objects for use-case input/output."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime


# ── Generate Image ──────────────────────────────────────

@dataclass
class GenerateImageInput:
    """Input for the GenerateImage use case."""

    user_id: uuid.UUID
    prompt: str
    parameters: dict = field(default_factory=dict)


@dataclass
class GenerateImageOutput:
    """Output from the GenerateImage use case."""

    task_id: uuid.UUID
    status: str
    created_at: datetime


# ── Get Task ────────────────────────────────────────────

@dataclass
class GetTaskOutput:
    """Output from the GetTask use case."""

    task_id: uuid.UUID
    status: str
    prompt: str
    parameters: dict
    result_url: str | None
    error_message: str | None
    cost: float | None
    provider_used: str | None
    created_at: datetime
    completed_at: datetime | None


# ── Top-Up Balance ──────────────────────────────────────

@dataclass
class TopUpBalanceInput:
    """Input for the TopUpBalance use case."""

    user_id: uuid.UUID
    amount: float
    idempotency_key: str


@dataclass
class TopUpBalanceOutput:
    """Output from the TopUpBalance use case."""

    transaction_id: uuid.UUID
    new_balance: float


# ── Process Task (Worker) ──────────────────────────────

@dataclass
class ProcessTaskInput:
    """Input for the ProcessTask (worker) use case."""

    task_id: uuid.UUID
