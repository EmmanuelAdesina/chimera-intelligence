"""YesWeHack collector."""

from typing import Any

from app.contracts.collectors import Collector
from app.domain.opportunity.entities.program import Program
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class YesWeHackCollector(Collector):
    platform_name = "yeswehack"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.yeswehack.start")
        logger.info("collector.yeswehack.complete", count=0)
        return []
