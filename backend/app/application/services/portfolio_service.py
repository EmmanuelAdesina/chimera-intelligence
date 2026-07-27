"""Default PortfolioManager implementation."""

from app.domain.portfolio.contracts.repository import PortfolioRepository
from app.domain.portfolio.contracts.services import PortfolioManager
from app.domain.portfolio.entities.portfolio_entry import PortfolioEntry


class DefaultPortfolioManager(PortfolioManager):
    """Portfolio operations backed by the PortfolioRepository."""

    def __init__(self, repository: PortfolioRepository) -> None:
        self._repository = repository

    async def add(self, entry: PortfolioEntry) -> PortfolioEntry:
        return await self._repository.save_portfolio_entry(entry)

    async def list_by_status(self, status: str | None = None) -> list[PortfolioEntry]:
        return await self._repository.list_portfolio(status)
