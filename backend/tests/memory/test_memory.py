"""Tests for memory layer."""

import pytest

from app.platform.config.pydantic_config import PydanticConfig
from app.platform.container import Container
from app.platform.contracts.events import ChangeDetectedEvent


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
    )
    c = Container(config)
    yield c
    await c.close()


@pytest.mark.asyncio
async def test_record_change(container) -> None:
    event = ChangeDetectedEvent(program_id=1, change_type="scope_added", description="test")
    await container.memory.record_change(event)  # Should not raise
