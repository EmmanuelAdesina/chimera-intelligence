"""Shared pytest fixtures.

Sets safe environment defaults before any app module is imported, so
tests never depend on a real .env file or a live Postgres instance.
"""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest

os.environ.setdefault("POSTGRES_HOST", "localhost")
os.environ.setdefault("POSTGRES_USER", "test")
os.environ.setdefault("POSTGRES_PASSWORD", "test")
os.environ.setdefault("POSTGRES_DB", "test")
os.environ.setdefault("LOG_JSON", "false")


@pytest.fixture(scope="session")
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture()
def test_app():
    from app.main import create_app

    return create_app()


@pytest.fixture()
def client(test_app) -> Iterator["TestClient"]:  # noqa: F821
    from fastapi.testclient import TestClient

    with TestClient(test_app) as c:
        yield c
