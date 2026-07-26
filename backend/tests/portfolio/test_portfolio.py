"""Tests for portfolio manager."""

import pytest

from app.platform.config.pydantic_config import PydanticConfig
from app.platform.container import Container
from app.platform.contracts.models import PortfolioEntry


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
async def test_add_and_list_portfolio(container) -> None:
    entry = PortfolioEntry(program_id=1, status="watchlist", priority=95.0)
    saved = await container.portfolio.add(entry)
    assert saved.id is not None

    entries = await container.portfolio.list_by_status("watchlist")
    assert len(entries) == 1
    assert entries[0].priority == 95.0
