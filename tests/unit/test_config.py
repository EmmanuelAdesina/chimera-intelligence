"""Unit tests for app configuration."""

from __future__ import annotations

from app.config import Settings


def test_settings_load_from_env(monkeypatch) -> None:
    monkeypatch.setenv("POSTGRES_USER", "alice")
    monkeypatch.setenv("POSTGRES_PASSWORD", "secret")
    monkeypatch.setenv("POSTGRES_HOST", "db.internal")
    monkeypatch.setenv("POSTGRES_DB", "chimera_test")

    settings = Settings()

    assert settings.postgres_user == "alice"
    assert settings.postgres_db == "chimera_test"


def test_database_url_is_well_formed(monkeypatch) -> None:
    monkeypatch.setenv("POSTGRES_USER", "alice")
    monkeypatch.setenv("POSTGRES_PASSWORD", "secret")
    monkeypatch.setenv("POSTGRES_HOST", "db.internal")
    monkeypatch.setenv("POSTGRES_PORT", "5432")
    monkeypatch.setenv("POSTGRES_DB", "chimera_test")

    settings = Settings()

    assert settings.database_url.startswith("postgresql+psycopg://")
    assert "db.internal:5432" in settings.database_url
    assert settings.database_url.endswith("/chimera_test")


def test_async_database_url_uses_asyncpg_driver(monkeypatch) -> None:
    monkeypatch.setenv("POSTGRES_USER", "alice")
    monkeypatch.setenv("POSTGRES_PASSWORD", "secret")
    monkeypatch.setenv("POSTGRES_HOST", "db.internal")
    monkeypatch.setenv("POSTGRES_DB", "chimera_test")

    settings = Settings()

    assert settings.async_database_url.startswith("postgresql+asyncpg://")


def test_environment_defaults_to_local() -> None:
    settings = Settings(_env_file=None)
    assert settings.environment == "local"


def test_api_prefix_defaults_to_api_no_version() -> None:
    settings = Settings(_env_file=None)
    assert settings.api_prefix == "/api"
