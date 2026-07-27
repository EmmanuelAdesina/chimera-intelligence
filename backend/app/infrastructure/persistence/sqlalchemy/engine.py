"""SQLAlchemy engine and session factory."""

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.infrastructure.config.interface import Config


def build_engine(config: Config):
    return create_async_engine(
        config.database_url,
        echo=config.debug,
        future=True,
        pool_pre_ping=True,
        pool_recycle=300,
        pool_size=10,
        max_overflow=20,
    )


def build_session_factory(engine):
    from sqlalchemy.ext.asyncio import AsyncSession
    return async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False, autoflush=False, autocommit=False)
