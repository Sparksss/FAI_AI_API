"""Domain enumerations and value objects."""

from enum import StrEnum


class TaskStatus(StrEnum):
    """Lifecycle states for a generation task."""

    CREATED = "created"
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class TransactionType(StrEnum):
    """Types of balance transactions."""

    TOPUP = "topup"
    CHARGE = "charge"
    REFUND = "refund"


class WebhookDeliveryStatus(StrEnum):
    """Webhook delivery attempt statuses."""

    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"


class CircuitBreakerState(StrEnum):
    """Circuit breaker FSM states."""

    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"
