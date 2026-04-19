"""Service interfaces — ABCs for external integrations."""

from __future__ import annotations

from abc import ABC, abstractmethod


class ImageProviderInterface(ABC):
    """Contract for image generation providers (Fal.ai, fallback, etc.)."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable provider name."""
        ...

    @abstractmethod
    async def generate(self, prompt: str, parameters: dict) -> str:
        """Generate an image and return its URL.

        Raises:
            ProviderError: If the provider fails.
        """
        ...

    @abstractmethod
    async def health_check(self) -> bool:
        """Return True if the provider is reachable."""
        ...


class WebhookSenderInterface(ABC):
    """Contract for delivering webhook notifications."""

    @abstractmethod
    async def send(self, url: str, payload: dict, secret: str) -> tuple[int, str]:
        """POST *payload* to *url*, signing with *secret*.

        Returns:
            (status_code, response_body)
        Raises:
            Exception on network failure.
        """
        ...


class TaskQueueInterface(ABC):
    """Contract for enqueueing background tasks."""

    @abstractmethod
    async def enqueue_task(self, task_id: str) -> None:
        """Enqueue a generation task for the worker."""
        ...

    @abstractmethod
    async def enqueue_webhook(self, task_id: str, attempt: int) -> None:
        """Enqueue a webhook delivery job."""
        ...


class RateLimiterInterface(ABC):
    """Contract for rate-limiting checks."""

    @abstractmethod
    async def is_allowed(self, user_id: str, endpoint: str) -> bool:
        """Return True if the request is within the rate limit."""
        ...

    @abstractmethod
    async def get_retry_after(self, user_id: str, endpoint: str) -> int:
        """Return seconds until the user can retry."""
        ...
