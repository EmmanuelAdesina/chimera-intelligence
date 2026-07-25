"""Liveness and dependency-readiness API endpoints."""

from dataclasses import dataclass
from typing import Annotated, Literal, Protocol

from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from structlog import get_logger

router = APIRouter(tags=["health"])
logger = get_logger(__name__)


class DatabaseProbe(Protocol):
    """Minimum database interface needed for readiness checks."""

    async def connect(self): ...  # noqa: ANN201


class RedisProbe(Protocol):
    """Minimum Redis interface needed for readiness checks."""

    async def ping(self) -> bool: ...


@dataclass(frozen=True)
class HealthService:
    """Checks required infrastructure without exposing implementation details to routes."""

    database: DatabaseProbe
    redis: RedisProbe

    async def readiness(self) -> dict[str, Literal["ok", "unavailable"]]:
        """Probe database and Redis independently, returning component state."""
        database_status = "ok"
        redis_status = "ok"
        try:
            async with self.database.connect() as connection:
                await connection.execute(text("SELECT 1"))
        except Exception:  # Infrastructure detail is logged but never sent to clients.
            logger.warning("health_database_unavailable", exc_info=True)
            database_status = "unavailable"
        try:
            await self.redis.ping()
        except Exception:
            logger.warning("health_redis_unavailable", exc_info=True)
            redis_status = "unavailable"
        return {"database": database_status, "redis": redis_status}


def get_health_service(request: Request) -> HealthService:
    """Inject health dependencies initialized by the FastAPI lifespan."""
    return HealthService(database=request.app.state.database_engine, redis=request.app.state.redis)


@router.get("/health/live", status_code=status.HTTP_200_OK)
async def liveness() -> dict[str, str]:
    """Report whether the API process can serve requests."""
    return {"status": "ok"}


@router.get("/health/ready")
async def readiness(
    service: Annotated[HealthService, Depends(get_health_service)],
) -> JSONResponse:
    """Report whether all mandatory backing services are reachable."""
    checks = await service.readiness()
    healthy = all(component == "ok" for component in checks.values())
    return JSONResponse(
        status_code=status.HTTP_200_OK if healthy else status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"status": "ok" if healthy else "unavailable", "checks": checks},
    )
