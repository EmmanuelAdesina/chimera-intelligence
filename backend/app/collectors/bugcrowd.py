"""Bugcrowd collector."""

from typing import Any

from app.contracts.collectors import Collector
from app.domain.opportunity.entities.program import Program
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class BugcrowdCollector(Collector):
    platform_name = "bugcrowd"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.bugcrowd.start")
        programs = [
            Program(
                name="Global Retail BugCrowd",
                platform="bugcrowd",
                url="https://bugcrowd.com/global-retail",
                status="active",
                reward_min=250.0,
                reward_max=10000.0,
                automation_policy={"tier": "A", "requires_human_review": True},
            ),
        ]
        logger.info("collector.bugcrowd.complete", count=len(programs))
        return programs
