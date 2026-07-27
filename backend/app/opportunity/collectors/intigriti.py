"""Intigriti collector."""

from typing import Any

from app.domain.entities import Program
from app.infrastructure.logging.structlog_config import get_logger

logger = get_logger(__name__)


class IntigritiCollector:
    platform_name = "intigriti"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.intigriti.start")
        logger.info("collector.intigriti.complete", count=0)
        return []
