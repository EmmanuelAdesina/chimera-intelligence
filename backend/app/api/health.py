"""Health check endpoints.

Deep checks with latency metrics.
"""

from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, Depends, Request, status
from pydantic import BaseModel, Field

from app.api.dependencies import get_container
from app.platform.container import Container

router = APIRouter(tags=["health"])


class ServiceHealth(BaseModel):
    name: str
    status: str
    latency_ms: float
    details: dict[str, Any] = Field(default_factory=dict)


class HealthResponse(BaseModel):
    status: str
    version: str
    environment: str
    timestamp: datetime
    services: list[ServiceHealth]


@router.get("/health", response_model=HealthResponse)
async def health_check(request: Request, container: Container = Depends(get_container)) -> HealthResponse:
    import time

    timestamp = datetime.now(timezone.utc)

    # DB check
    db_start = time.perf_counter()
    db_ok = True
    db_error = None
    try:
        from sqlalchemy import text
        # Lightweight pool checkout via persistence engine
        engine = container.persistence._engine
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
    except Exception as exc:
        db_ok = False
        db_error = str(exc)
    db_latency = (time.perf_counter() - db_start) * 1000

    # Cache check
    cache_start = time.perf_counter()
    cache_ok = await container.cache.ping()
    cache_latency = (time.perf_counter() - cache_start) * 1000

    services = [
        ServiceHealth(name="database", status="ok" if db_ok else "unavailable", latency_ms=round(db_latency, 2), details={"error": db_error} if db_error else {}),
        ServiceHealth(name="cache", status="ok" if cache_ok else "unavailable", latency_ms=round(cache_latency, 2)),
    ]

    overall = "ok" if all(s.status == "ok" for s in services) else "degraded"

    return HealthResponse(
        status=overall,
        version="1.0.0",
        environment=container.config.environment,
        timestamp=timestamp,
        services=services,
    )
