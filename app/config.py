"""Application configuration via environment variables."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application settings loaded from environment / .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── Application ─────────────────────────────────────
    app_name: str = "fal-ai-generation-service"
    app_env: str = "development"
    app_debug: bool = False
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    # ── PostgreSQL ──────────────────────────────────────
    database_url: str = Field(
        default="postgresql+asyncpg://fal_user:fal_secret_password@postgres:5432/fal_generation",
    )

    # ── Redis ───────────────────────────────────────────
    redis_url: str = Field(default="redis://redis:6379/0")

    # ── Fal.ai Provider ────────────────────────────────
    fal_key: str = Field(default="")
    fal_model: str = Field(default="fal-ai/flux/dev")
    fal_timeout: int = Field(default=120)

    # ── Generation ──────────────────────────────────────
    generation_cost: float = Field(default=0.05)
    generation_max_retries: int = Field(default=3)
    generation_retry_base_delay: int = Field(default=15)

    # ── Rate Limiting ───────────────────────────────────
    rate_limit_max_requests: int = Field(default=10)
    rate_limit_window_seconds: int = Field(default=60)
    rate_limit_block_seconds: int = Field(default=60)

    # ── Webhook ─────────────────────────────────────────
    webhook_max_retries: int = Field(default=5)
    webhook_retry_interval: int = Field(default=15)
    webhook_timeout: int = Field(default=10)

    # ── Circuit Breaker ─────────────────────────────────
    circuit_breaker_failure_threshold: int = Field(default=5)
    circuit_breaker_cooldown_seconds: int = Field(default=60)

    # ── Logging ─────────────────────────────────────────
    log_level: str = Field(default="INFO")
    log_dir: str = Field(default="/var/log/app")
    log_retention_days: int = Field(default=7)


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()
