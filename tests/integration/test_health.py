"""Integration tests for health check endpoints.

These exercise the real FastAPI app via TestClient. The readiness
check will report "degraded" in CI environments without a live
Postgres instance — that is expected and asserted rather than treated
as a failure, since the point of the test is verifying the endpoint's
behavior and shape, not that infrastructure is running.
"""

from __future__ import annotations


def test_liveness_returns_ok(client) -> None:
    response = client.get("/api/health/live")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "Chimera"
    assert "version" in body


def test_readiness_reports_dependency_status(client) -> None:
    response = client.get("/api/health/ready")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] in {"ok", "degraded"}
    assert set(body["dependencies"].keys()) == {"database"}
    assert body["dependencies"]["database"] in {"ok", "error"}


def test_openapi_schema_is_available(client) -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["title"] == "Chimera"
    assert "/api/health/live" in schema["paths"]
