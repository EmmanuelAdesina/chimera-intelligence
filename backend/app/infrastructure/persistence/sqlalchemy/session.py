"""SQLAlchemy engine, session factory, and SessionProvider adapter."""

from contextlib import asynccontextmanager
from typing import Any

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.infrastructure.config.interface import Config
from app.infrastructure.persistence.interface import SessionProvider


def build_engine(config: Config) -> AsyncEngine:
    url = config.database_url
    kwargs: dict[str, Any] = {
        "echo": config.debug,
        "future": True,
        "pool_pre_ping": True,
    }
    # Queue-pool options only apply to server-side DBs (not SQLite file/memory).
    if not url.startswith("sqlite"):
        kwargs.update(pool_recycle=300, pool_size=10, max_overflow=20)
    return create_async_engine(url, **kwargs)


def build_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False, autoflush=False, autocommit=False
    )


class SQLAlchemySessionProvider(SessionProvider):
    """Tech-neutral session provider backed by SQLAlchemy."""

    def __init__(self, config: Config) -> None:
        self._engine = build_engine(config)
        self._factory = build_session_factory(self._engine)

    @asynccontextmanager
    async def session(self):
        async with self._factory() as session:
            yield session

    async def dispose(self) -> None:
        await self._engine.dispose()

    @property
    def engine(self) -> AsyncEngine:
        return self._engine
