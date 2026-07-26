"""API router aggregator + health endpoints.

Milestone 2 adds `programs.py` (Program CRUD) and includes it here,
e.g.:
    from app.api import programs
    api_router.include_router(programs.router, prefix="/programs", tags=["programs"])

Health checks live directly in this module rather than a separate file
since there's only one small set of them — split out if that changes.
"""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy import text

from app.config import get_settings
from app.database import AsyncSessionLocal
from app.utils.logger import get_logger

logger = get_logger(__name__)
api_router = APIRouter()


class LivenessResponse(BaseModel):
    status: Literal["ok"] = "ok"
    service: str
    version: str


class DependencyStatus(BaseModel):
    database: Literal["ok", "error"]


class ReadinessResponse(BaseModel):
    status: Literal["ok", "degraded"]
    dependencies: DependencyStatus


@api_router.get("/health/live", response_model=LivenessResponse, tags=["health"])
async def liveness() -> LivenessResponse:
    """Cheap check that the process is running. No I/O."""
    settings = get_settings()
    return LivenessResponse(service=settings.app_name, version=settings.app_version)


@api_router.get("/health/ready", response_model=ReadinessResponse, tags=["health"])
async def readiness() -> ReadinessResponse:
    """Verify downstream dependencies are reachable.

    Only checks the database in Milestone 1. Redis is added here once
    it's actually wired up in Milestone 5.
    """
    db_status: Literal["ok", "error"] = "ok"
    try:
        async with AsyncSessionLocal() as session:
            await session.execute(text("SELECT 1"))
    except Exception:
        logger.warning("readiness_db_check_failed", exc_info=True)
        db_status = "error"

    overall = "ok" if db_status == "ok" else "degraded"

    return ReadinessResponse(
        status=overall,
        dependencies=DependencyStatus(database=db_status),
    )
