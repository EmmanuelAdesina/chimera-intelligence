"""Intigriti collector."""

from typing import Any

from app.contracts.collectors import Collector
from app.domain.opportunity.entities.program import Program
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class IntigritiCollector(Collector):
    platform_name = "intigriti"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.intigriti.start")
        logger.info("collector.intigriti.complete", count=0)
        return []
