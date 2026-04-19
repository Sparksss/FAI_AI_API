"""Task entity — represents an image generation job."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.domain.enums import TaskStatus


# Valid state transitions for the task FSM
_VALID_TRANSITIONS: dict[TaskStatus, set[TaskStatus]] = {
    TaskStatus.CREATED: {TaskStatus.QUEUED, TaskStatus.FAILED},
    TaskStatus.QUEUED: {TaskStatus.PROCESSING, TaskStatus.FAILED},
    TaskStatus.PROCESSING: {TaskStatus.COMPLETED, TaskStatus.FAILED},
    TaskStatus.FAILED: {TaskStatus.QUEUED},  # retry
    TaskStatus.COMPLETED: set(),
}


@dataclass
class Task:
    """Represents an image generation task with FSM lifecycle."""

    id: uuid.UUID = field(default_factory=uuid.uuid4)
    user_id: uuid.UUID = field(default_factory=uuid.uuid4)
    status: TaskStatus = TaskStatus.CREATED
    prompt: str = ""
    parameters: dict = field(default_factory=dict)
    result_url: str | None = None
    error_message: str | None = None
    cost: float | None = None
    provider_used: str | None = None
    retry_count: int = 0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: datetime | None = None

    def can_transition_to(self, target: TaskStatus) -> bool:
        """Check whether transitioning to *target* is valid."""
        return target in _VALID_TRANSITIONS.get(self.status, set())

    def transition_to(self, target: TaskStatus) -> None:
        """Transition to *target* status if valid, else raise."""
        from app.domain.exceptions import InvalidTaskTransitionError

        if not self.can_transition_to(target):
            raise InvalidTaskTransitionError(self.status, target)
        self.status = target
        self.updated_at = datetime.now(timezone.utc)
        if target == TaskStatus.COMPLETED:
            self.completed_at = datetime.now(timezone.utc)
