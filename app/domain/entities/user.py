"""User entity — pure domain object, no framework deps."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class User:
    """Represents a registered API consumer."""

    id: uuid.UUID = field(default_factory=uuid.uuid4)
    api_key: str = ""
    name: str = ""
    balance: float = 0.0
    webhook_url: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
