"""Tests for health endpoint."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import create_app
from app.platform.cache import MemoryCache
from app.platform.config.pydantic_config import PydanticConfig
from app.platform.persistence.sqlalchemy import SQLAlchemyPersistence


@pytest.fixture
def test_config():
    return PydanticConfig(
        environment="testing",
        debug=True,
        secret_key="test-secret-key-that-is-32-chars-long!!",
        database_url="sqlite+aiosqlite:///:memory:",
        redis_url="redis://localhost:6379/1",
        persistence_provider="sqlalchemy",
        cache_provider="memory",
        event_bus_provider="local",
    )


@pytest.fixture
async def client(test_config):
    from app.platform.container import Container
    from app.main import app

    # Override container for tests
    container = Container(test_config)
    app.state.container = container

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    await container.close()


@pytest.mark.asyncio
async def test_health_returns_200(client: AsyncClient) -> None:
    response = await client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] in ("ok", "degraded")
    assert len(data["services"]) >= 1


@pytest.mark.asyncio
async def test_root_endpoint(client: AsyncClient) -> None:
    response = await client.get("/")
    assert response.status_code == 200
    assert "Chimera" in response.json()["message"]
