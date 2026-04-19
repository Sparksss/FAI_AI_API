"""Repository interfaces — ABCs that the infrastructure layer implements."""

from __future__ import annotations

import uuid
from abc import ABC, abstractmethod

from app.domain.entities.task import Task
from app.domain.entities.transaction import Transaction
from app.domain.entities.user import User
from app.domain.entities.webhook_delivery import WebhookDelivery


class UserRepository(ABC):
    """Persistence contract for User entities."""

    @abstractmethod
    async def get_by_id(self, user_id: uuid.UUID) -> User | None: ...

    @abstractmethod
    async def get_by_api_key(self, api_key: str) -> User | None: ...

    @abstractmethod
    async def create(self, user: User) -> User: ...

    @abstractmethod
    async def update_balance(self, user_id: uuid.UUID, new_balance: float) -> None: ...


class TaskRepository(ABC):
    """Persistence contract for Task entities."""

    @abstractmethod
    async def get_by_id(self, task_id: uuid.UUID) -> Task | None: ...

    @abstractmethod
    async def create(self, task: Task) -> Task: ...

    @abstractmethod
    async def update(self, task: Task) -> None: ...


class TransactionRepository(ABC):
    """Persistence contract for Transaction entities."""

    @abstractmethod
    async def create(self, txn: Transaction) -> Transaction: ...

    @abstractmethod
    async def get_by_idempotency_key(self, key: str) -> Transaction | None: ...

    @abstractmethod
    async def list_by_user(
        self, user_id: uuid.UUID, limit: int = 50
    ) -> list[Transaction]: ...


class WebhookDeliveryRepository(ABC):
    """Persistence contract for WebhookDelivery entities."""

    @abstractmethod
    async def create(self, delivery: WebhookDelivery) -> WebhookDelivery: ...

    @abstractmethod
    async def list_by_task(self, task_id: uuid.UUID) -> list[WebhookDelivery]: ...
