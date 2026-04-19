"""Transaction entity — records every balance mutation."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.domain.enums import TransactionType


@dataclass
class Transaction:
    """Immutable record of a balance change."""

    id: uuid.UUID = field(default_factory=uuid.uuid4)
    user_id: uuid.UUID = field(default_factory=uuid.uuid4)
    type: TransactionType = TransactionType.TOPUP
    amount: float = 0.0
    balance_after: float = 0.0
    reference_id: uuid.UUID | None = None
    idempotency_key: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
