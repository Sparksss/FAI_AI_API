"""WebhookDelivery entity — tracks each delivery attempt."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.domain.enums import WebhookDeliveryStatus


@dataclass
class WebhookDelivery:
    """One attempt to deliver a webhook notification."""

    id: uuid.UUID = field(default_factory=uuid.uuid4)
    task_id: uuid.UUID = field(default_factory=uuid.uuid4)
    url: str = ""
    attempt_number: int = 1
    status_code: int | None = None
    response_body: str | None = None
    status: WebhookDeliveryStatus = WebhookDeliveryStatus.PENDING
    next_retry_at: datetime | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
