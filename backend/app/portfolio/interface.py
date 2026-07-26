"""Portfolio manager interface."""

from typing import Protocol

from app.platform.contracts.models import PortfolioEntry


class PortfolioManager(Protocol):
    """Manages active programs, watchlist, and completed research."""

    async def add(self, entry: PortfolioEntry) -> PortfolioEntry: ...
    async def list_by_status(self, status: str | None = None) -> list[PortfolioEntry]: ...
