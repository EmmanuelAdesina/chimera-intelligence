"""Application configuration sourced exclusively from environment variables."""

from functools import lru_cache
from typing import Literal

from pydantic import PostgresDsn, RedisDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Validated runtime settings for the Chimera backend."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="CHIMERA_",
        case_sensitive=False,
        extra="ignore",
    )

    environment: Literal["development", "test", "staging", "production"] = "development"
    debug: bool = False
    database_url: PostgresDsn = "postgresql+asyncpg://chimera:chimera@localhost:5432/chimera"
    redis_url: RedisDsn = "redis://localhost:6379/0"
    log_level: str = "INFO"
    celery_task_always_eager: bool = False
    api_title: str = "Chimera Intelligence API"
    api_version: str = "0.1.0"


@lru_cache
def get_settings() -> Settings:
    """Return the process-wide immutable settings instance."""
    return Settings()
