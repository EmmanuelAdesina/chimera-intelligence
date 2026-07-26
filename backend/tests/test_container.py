"""Tests for DI container."""

import pytest

from app.platform.config.pydantic_config import PydanticConfig
from app.platform.container import Container


@pytest.fixture
async def container():
    config = PydanticConfig(
        environment="testing",
        debug=True,
        secret_key="test-secret-key-that-is-32-chars-long!!",
        database_url="sqlite+aiosqlite:///:memory:",
        redis_url="redis://localhost:6379/1",
        persistence_provider="sqlalchemy",
        cache_provider="memory",
        event_bus_provider="local",
    )
    c = Container(config)
    yield c
    await c.close()


@pytest.mark.asyncio
async def test_container_has_all_deps(container: Container) -> None:
    assert container.persistence is not None
    assert container.cache is not None
    assert container.event_bus is not None
    assert container.ranker is not None
    assert container.portfolio is not None
    assert container.memory is not None
