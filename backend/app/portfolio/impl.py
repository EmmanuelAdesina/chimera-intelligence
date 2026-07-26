"""Default portfolio manager."""

from app.platform.contracts.models import PortfolioEntry
from app.platform.logging.structlog_config import get_logger
from app.platform.persistence.interface import Persistence
from app.portfolio.interface import PortfolioManager

logger = get_logger(__name__)


class DefaultPortfolioManager:
    """Portfolio operations backed by persistence."""

    def __init__(self, persistence: Persistence) -> None:
        self._persistence = persistence

    async def add(self, entry: PortfolioEntry) -> PortfolioEntry:
        result = await self._persistence.save_portfolio_entry(entry)
        logger.info("portfolio.added", program_id=entry.program_id, status=entry.status)
        return result

    async def list_by_status(self, status: str | None = None) -> list[PortfolioEntry]:
        return await self._persistence.list_portfolio(status)
