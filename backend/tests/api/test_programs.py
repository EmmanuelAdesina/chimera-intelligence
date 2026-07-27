"""Tests for the programs + capabilities API endpoints."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture
def client(container):
    app.state.container = container
    transport = ASGITransport(app=app)
    return AsyncClient(transport=transport, base_url="http://test")


@pytest.mark.asyncio
async def test_collect_endpoint(client) -> None:
    async with client as ac:
        response = await ac.post("/api/v1/programs/collect")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["programs"] == 3


@pytest.mark.asyncio
async def test_capabilities_endpoint_roundtrip(client) -> None:
    async with client as ac:
        # initially empty
        resp = await ac.get("/api/v1/capabilities/")
        assert resp.status_code == 200
        assert resp.json()["capabilities"] == {}

        # toggle on (persists + publishes snapshot -> kernel cache)
        resp = await ac.put(
            "/api/v1/capabilities/feature.x", json={"key": "feature.x", "active": True}
        )
        assert resp.status_code == 200
        assert resp.json()["active"] is True

        # kernel cache now reflects it (read path, O(1))
        resp = await ac.get("/api/v1/capabilities/")
        assert resp.json()["capabilities"].get("feature.x") is True
