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


app = create_app()
