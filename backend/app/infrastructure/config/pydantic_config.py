"""Pydantic-based configuration implementation.

All values from environment variables. No hardcoded secrets. No business logic.
``database_url`` is a real field so it can be overridden (tests point it at
SQLite); when unset it defaults to the postgres-derived URL.
"""

from functools import lru_cache
from typing import Any, Literal

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class PydanticConfig(BaseSettings):
    """Production configuration sourced from environment."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    environment: Literal["development", "testing", "production"] = "development"
    debug: bool = False
    secret_key: str = Field(min_length=32)
    log_level: str = "INFO"

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_user: str = "chimera"
    postgres_password: str = "chimera"
    postgres_db: str = "chimera"

    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/0"
    celery_result_backend: str = "redis://localhost:6379/0"

    neo4j_url: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "neo4j"

    opensearch_url: str = "http://localhost:9200"

    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    # Explicit database URL overrides the postgres-derived default.
    database_url: str | None = None

    persistence_provider: str = "sqlalchemy"
    cache_provider: str = "redis"
    knowledge_provider: str = "sqlalchemy"
    event_bus_provider: str = "local"
    notifier_provider: str = "telegram"

    telegram_bot_token: str | None = None
    telegram_chat_id: str | None = None

    @field_validator("cors_origins", mode="before")
    @classmethod
    def _parse_cors(cls, v: Any) -> list[str]:
        if isinstance(v, str):
            return [o.strip() for o in v.split(",") if o.strip()]
        return v or []

    @model_validator(mode="after")
    def _resolve_database_url(self) -> "PydanticConfig":
        if not self.database_url:
            self.database_url = (
                f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
                f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
            )
        return self

    @property
    def is_development(self) -> bool:
        return self.environment == "development"

    @property
    def is_testing(self) -> bool:
        return self.environment == "testing"

    @property
    def is_production(self) -> bool:
        return self.environment == "production"


@lru_cache
def get_config() -> PydanticConfig:
    return PydanticConfig()
