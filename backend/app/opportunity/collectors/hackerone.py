"""HackerOne collector.

Fetches and normalizes HackerOne programs.
V1: Returns high-quality mock data for continuous operation.
"""

from typing import Any

from app.platform.contracts.models import Program, ScopeAsset
from app.platform.logging.structlog_config import get_logger
from app.opportunity.collectors.interface import Collector

logger = get_logger(__name__)


class HackerOneCollector:
    """HackerOne platform collector."""

    platform_name = "hackerone"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.hackerone.start")
        programs: list[Program] = []
        try:
            async with __import__("httpx").AsyncClient(timeout=10.0) as client:
                resp = await client.get("https://hackerone.com/programs.json")
                if resp.status_code == 200:
                    # Live parsing would go here
                    pass
        except Exception as exc:
            logger.debug("collector.hackerone.live_failed", error=str(exc))

        # Mock data for V1 operation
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

        for raw in raw_programs:
            programs.append(Program(**raw))

        logger.info("collector.hackerone.complete", count=len(programs))
        return programs
