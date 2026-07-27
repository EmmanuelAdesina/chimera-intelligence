"""Shared test fixtures.

Sets sane environment defaults (so importing ``app.main`` at collection time,
which calls ``get_config()``, does not require real env vars) and provides a
fully-wired container backed by an in-memory SQLite database.
"""

import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-that-is-32-chars-long!!")
os.environ.setdefault("ENVIRONMENT", "testing")

import pytest
import pytest_asyncio

from app.infrastructure.config.pydantic_config import PydanticConfig
from app.infrastructure.persistence.sqlalchemy.base import Base
from app.kernel.container import Container


@pytest.fixture
def test_config() -> PydanticConfig:
    return PydanticConfig(
        environment="testing",
        debug=False,
        secret_key="x" * 32,
        database_url="sqlite+aiosqlite:///:memory:",
        redis_url="redis://localhost:0/1",
        cache_provider="memory",
        event_bus_provider="local",
    )


@pytest_asyncio.fixture
async def container(test_config: PydanticConfig):
    c = Container(test_config)
    async with c.sessions.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield c
    await c.close()
