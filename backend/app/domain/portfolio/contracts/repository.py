"""Portfolio persistence ports."""

from typing import Protocol, runtime_checkable

from app.domain.portfolio.entities.portfolio_entry import PortfolioEntry


@runtime_checkable
class PortfolioRepository(Protocol):
    async def save_portfolio_entry(self, entry: PortfolioEntry) -> PortfolioEntry: ...
    async def list_portfolio(self, status: str | None = None) -> list[PortfolioEntry]: ...
