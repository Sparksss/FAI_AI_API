"""Domain exceptions — framework-independent error types."""


class DomainError(Exception):
    """Base exception for all domain errors."""

    def __init__(self, message: str = "A domain error occurred"):
        self.message = message
        super().__init__(self.message)


class InsufficientBalanceError(DomainError):
    """Raised when user balance is too low to cover a generation cost."""

    def __init__(self, balance: float, cost: float):
        self.balance = balance
        self.cost = cost
        super().__init__(
            f"Insufficient balance: {balance:.4f} available, {cost:.4f} required"
        )


class TaskNotFoundError(DomainError):
    """Raised when a requested task does not exist."""

    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Task not found: {task_id}")


class UserNotFoundError(DomainError):
    """Raised when a user for the given API key does not exist."""

    def __init__(self, identifier: str = ""):
        super().__init__(f"User not found: {identifier}")


class DuplicateTransactionError(DomainError):
    """Raised when an idempotency key has already been used."""

    def __init__(self, idempotency_key: str):
        self.idempotency_key = idempotency_key
        super().__init__(
            f"Transaction with idempotency key already exists: {idempotency_key}"
        )


class ProviderError(DomainError):
    """Raised when an external image provider fails."""

    def __init__(self, provider: str, detail: str = ""):
        self.provider = provider
        super().__init__(f"Provider '{provider}' error: {detail}")


class RateLimitExceededError(DomainError):
    """Raised when a user exceeds the rate limit."""

    def __init__(self, retry_after: int):
        self.retry_after = retry_after
        super().__init__(f"Rate limit exceeded. Retry after {retry_after}s")


class InvalidTaskTransitionError(DomainError):
    """Raised when an invalid status transition is attempted."""

    def __init__(self, current: str, target: str):
        super().__init__(
            f"Invalid task transition: {current} → {target}"
        )
