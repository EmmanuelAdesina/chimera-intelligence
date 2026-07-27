"""Portfolio-domain service port."""

from typing import Protocol, runtime_checkable

from app.domain.portfolio.entities.portfolio_entry import PortfolioEntry


@runtime_checkable
class PortfolioManager(Protocol):
    """Manages active programs, watchlist, and completed research."""

    async def add(self, entry: PortfolioEntry) -> PortfolioEntry: ...
    async def list_by_status(self, status: str | None = None) -> list[PortfolioEntry]: ...
