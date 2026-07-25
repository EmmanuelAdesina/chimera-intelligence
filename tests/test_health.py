"""Health endpoint contract tests."""

from backend.app.api.health import HealthService, get_health_service
from backend.app.config.settings import Settings
from backend.app.main import create_app
from fastapi.testclient import TestClient
from sqlalchemy import text


class HealthyConnection:
    """Minimal async connection used by the test double."""

    async def execute(self, statement: object) -> None:
        assert str(statement) == str(text("SELECT 1"))


class HealthyConnectionContext:
    """Async context manager returned by a test database engine."""

    async def __aenter__(self) -> HealthyConnection:
        return HealthyConnection()

    async def __aexit__(self, *args: object) -> None:
        return None


class HealthyDatabase:
    """Database probe that always succeeds."""

    def connect(self) -> HealthyConnectionContext:
        return HealthyConnectionContext()


class HealthyRedis:
    """Redis probe that always succeeds."""

    async def ping(self) -> bool:
        return True


class UnavailableRedis:
    """Redis probe that simulates an unavailable dependency."""

    async def ping(self) -> bool:
        raise ConnectionError("redis unavailable")


def build_client(redis: object) -> TestClient:
    """Build an isolated app with external dependencies replaced by probes."""
    app = create_app(Settings(environment="test"))
    app.dependency_overrides[get_health_service] = lambda: HealthService(HealthyDatabase(), redis)  # type: ignore[arg-type]
    return TestClient(app)


def test_liveness_does_not_require_dependencies() -> None:
    """Liveness stays available even if backing services have not been checked."""
    with build_client(UnavailableRedis()) as client:
        response = client.get("/api/v1/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_reports_healthy_dependencies() -> None:
    """Readiness returns component-level healthy state."""
    with build_client(HealthyRedis()) as client:
        response = client.get("/api/v1/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "checks": {"database": "ok", "redis": "ok"}}


def test_readiness_returns_service_unavailable_for_failed_dependency() -> None:
    """Readiness returns 503 and identifies the unavailable component."""
    with build_client(UnavailableRedis()) as client:
        response = client.get("/api/v1/health/ready")

    assert response.status_code == 503
    assert response.json()["checks"] == {"database": "ok", "redis": "unavailable"}
