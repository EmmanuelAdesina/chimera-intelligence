<<<<<<< HEAD
"""FastAPI application factory and lifecycle management."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker
from structlog import get_logger

from backend.app.api.router import api_router
from backend.app.config.logging import configure_logging
from backend.app.config.settings import Settings, get_settings
from backend.app.database.redis import build_redis_client
from backend.app.database.session import build_engine, build_session_factory

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Own connection-pool lifecycles; no connection is made until needed."""
    settings: Settings = app.state.settings
    engine: AsyncEngine = build_engine(settings)
    redis: Redis = build_redis_client(settings)
    session_factory: async_sessionmaker = build_session_factory(engine)
    app.state.database_engine = engine
    app.state.redis = redis
    app.state.session_factory = session_factory
    logger.info("application_started", environment=settings.environment)
    try:
        yield
    finally:
        await redis.aclose()
        await engine.dispose()
        logger.info("application_stopped")


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create a configurable API instance for production and isolated tests."""
    resolved_settings = settings or get_settings()
    configure_logging(level=resolved_settings.log_level)
    app = FastAPI(
        title=resolved_settings.api_title,
        version=resolved_settings.api_version,
        debug=resolved_settings.debug,
        lifespan=lifespan,
    )
    app.state.settings = resolved_settings
    app.include_router(api_router)

    # Mount frontend index at root
    frontend_dir = Path(__file__).resolve().parent.parent.parent / "frontend"
    if frontend_dir.exists():
        app.mount("/static", StaticFiles(directory=str(frontend_dir)), name="static")

        @app.get("/", include_in_schema=False)
        async def serve_frontend() -> FileResponse:
            return FileResponse(str(frontend_dir / "index.html"))

    return app
=======
"""FastAPI application entrypoint.

Run locally with:
    uvicorn app.main:app --reload

In production this is served by uvicorn behind the process manager
configured in the Dockerfile.
"""

from __future__ import annotations

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import api_router
from app.config import get_settings
from app.utils.logger import configure_logging, get_logger

configure_logging()
logger = get_logger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan: startup and shutdown hooks.

    Milestone 5 adds scheduler start/stop here once background workers
    exist. Nothing to start beyond logging for Milestone 1 — the DB
    engine's connection pool is created lazily on first use.
    """
    logger.info(
        "chimera_startup",
        environment=settings.environment,
        version=settings.app_version,
    )
    yield
    logger.info("chimera_shutdown")


def create_app() -> FastAPI:
    """Application factory.

    A factory (rather than a bare module-level `app`) keeps the app
    importable and configurable from tests without side effects at
    import time beyond logging/settings setup.
    """
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "Chimera V1 — Opportunity Intelligence Engine. "
            "Collects, normalizes, monitors, and ranks authorized bug "
            "bounty programs. Performs no security testing."
        ),
        lifespan=lifespan,
        debug=settings.debug,
    )

    application.include_router(api_router, prefix=settings.api_prefix)

    return application
>>>>>>> 7eee1ec (feat: updated all codebase)


app = create_app()
