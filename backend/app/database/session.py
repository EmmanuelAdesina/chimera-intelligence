"""Async SQLAlchemy engine and request-session dependencies."""

from collections.abc import AsyncIterator

from fastapi import Request
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from backend.app.config.settings import Settings


def build_engine(settings: Settings) -> AsyncEngine:
    """Create the application's async PostgreSQL engine without opening a connection."""
    return create_async_engine(
        str(settings.database_url),
        pool_pre_ping=True,
        echo=settings.debug,
    )


def build_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    """Create a session factory; transaction boundaries remain explicit to callers."""
    return async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def get_database_session_from_request(request: Request) -> AsyncIterator[AsyncSession]:
    """Yield a request-scoped session created during application startup."""
    async with request.app.state.session_factory() as session:
        yield session
