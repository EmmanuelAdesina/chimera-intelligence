"""Application configuration.

All configuration is sourced from environment variables (optionally via
a `.env` file in local development — see `.env.example`). Nothing is
hardcoded: the same image runs unmodified across dev/staging/prod.

Scope note: this file intentionally only covers what Milestone 1 needs
(app metadata + database). Redis/Celery settings are added in
Milestone 5 when background workers are actually built, rather than
speculatively now.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application settings.

    Every field maps to an environment variable of the same name
    (case-insensitive).
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Core app ---
    app_name: str = "Chimera"
    app_version: str = "1.0.0"
    environment: Literal["local", "development", "staging", "production"] = "local"
    debug: bool = False
    api_prefix: str = "/api"

    # --- Server ---
    host: str = "0.0.0.0"
    port: int = 8000

    # --- Database ---
    postgres_user: str = "chimera"
    postgres_password: str = "chimera"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "chimera"

    # --- Logging ---
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    log_json: bool = True

    @computed_field  # type: ignore[misc]
    @property
    def database_url(self) -> str:
        """Synchronous SQLAlchemy DSN (used by Alembic)."""
        dsn = PostgresDsn.build(
            scheme="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            path=self.postgres_db,
        )
        return str(dsn)

    @computed_field  # type: ignore[misc]
    @property
    def async_database_url(self) -> str:
        """Async SQLAlchemy DSN (used by the running application)."""
        dsn = PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            path=self.postgres_db,
        )
        return str(dsn)


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance.

    Cached so the environment is parsed once per process. Tests can
    override env vars and call `get_settings.cache_clear()`.
    """
    return Settings()
