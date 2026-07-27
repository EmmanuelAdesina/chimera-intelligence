"""Persistence SPI — tech-neutral session provider.

Knows nothing about programs, companies, or any business concept. Domain
repository ports are implemented by the SQLAlchemy adapters; this SPI only
hands them an async session.
"""

from typing import Protocol, runtime_checkable


@runtime_checkable
class SessionProvider(Protocol):
    """Provides async database sessions."""

    def session(self):  # -> AsyncContextManager[AsyncSession]
        """Yield an async session bound to the configured engine."""
        ...

    async def dispose(self) -> None: ...

    @property
    def engine(self):  # -> AsyncEngine
        """The underlying engine (used only by health checks / migrations)."""
        ...
