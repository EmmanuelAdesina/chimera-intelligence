<<<<<<< HEAD
"""Alembic environment for Chimera's async SQLAlchemy metadata."""

import asyncio
from logging.config import fileConfig

import backend.app.models  # noqa: F401  # Import models so their metadata is registered.
from backend.app.config.settings import get_settings
from backend.app.database.base import Base
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

config.set_main_option("sqlalchemy.url", str(get_settings().database_url))
=======
"""Alembic migration environment.

Uses the synchronous `database_url` (psycopg) for migrations, even
though the app runs on the async engine at runtime — this is the
standard, simplest-to-debug Alembic setup.
"""

from __future__ import annotations

from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from app.config import get_settings
from app.database import Base

# Import all model modules here so they register on Base.metadata
# before autogenerate inspects it. Milestone 2 populates this, e.g.:
# from app.models import program, scope  # noqa: F401

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

settings = get_settings()
config.set_main_option("sqlalchemy.url", settings.database_url)

>>>>>>> 7eee1ec (feat: updated all codebase)
target_metadata = Base.metadata


def run_migrations_offline() -> None:
<<<<<<< HEAD
    """Run migrations without a live connection."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
=======
    """Run migrations without a live DB connection (generates SQL)."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
>>>>>>> 7eee1ec (feat: updated all codebase)
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
<<<<<<< HEAD
=======

>>>>>>> 7eee1ec (feat: updated all codebase)
    with context.begin_transaction():
        context.run_migrations()


<<<<<<< HEAD
def do_run_migrations(connection: Connection) -> None:
    """Configure and execute migration operations on a synchronous connection."""
    context.configure(connection=connection, target_metadata=target_metadata, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    """Create an async engine and run Alembic in its synchronous bridge."""
    connectable = async_engine_from_config(
=======
def run_migrations_online() -> None:
    """Run migrations against a live DB connection."""
    connectable = engine_from_config(
>>>>>>> 7eee1ec (feat: updated all codebase)
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
<<<<<<< HEAD
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)
    await connectable.dispose()
=======

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()
>>>>>>> 7eee1ec (feat: updated all codebase)


if context.is_offline_mode():
    run_migrations_offline()
else:
<<<<<<< HEAD
    asyncio.run(run_migrations_online())
=======
    run_migrations_online()
>>>>>>> 7eee1ec (feat: updated all codebase)
