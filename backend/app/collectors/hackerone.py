"""HackerOne collector."""

from typing import Any

from app.contracts.collectors import Collector
from app.domain.opportunity.entities.program import Program
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class HackerOneCollector(Collector):
    """HackerOne platform collector."""

    platform_name = "hackerone"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.hackerone.start")
        try:
            import httpx

            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get("https://hackerone.com/programs.json")
                if resp.status_code == 200:
                    pass  # live parsing would go here
        except Exception as exc:
            logger.debug("collector.hackerone.live_failed", error=str(exc))

        raw_programs = [
            {
                "name": "Example Corp H1",
                "platform": "hackerone",
                "url": "https://hackerone.com/example-corp",
                "status": "active",
                "reward_min": 500.0,
                "reward_max": 15000.0,
                "automation_policy": {"tier": "A", "requires_human_review": True},
            },
            {
                "name": "CloudSync Secure",
                "platform": "hackerone",
                "url": "https://hackerone.com/cloudsync",
                "status": "active",
                "reward_min": 1000.0,
                "reward_max": 25000.0,
                "automation_policy": {"tier": "B", "requires_human_review": True},
            },
        ]
        programs = [Program(**raw) for raw in raw_programs]
        logger.info("collector.hackerone.complete", count=len(programs))
        return programs
