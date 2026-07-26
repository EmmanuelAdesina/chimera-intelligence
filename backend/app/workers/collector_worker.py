<<<<<<< HEAD
"""Collector background worker."""

import asyncio
from structlog import get_logger

from backend.app.opportunity_engine.collectors import (
    HackerOneCollector,
    BugcrowdCollector,
    IntigritiCollector,
    YesWeHackCollector,
)
from backend.app.opportunity_engine.ranking.scoring import OpportunityScorer
from backend.app.opportunity_engine.monitoring.change_detector import ChangeDetector
from backend.app.company_intelligence.company_profile import CompanyProfileManager

logger = get_logger(__name__)


class CollectorWorker:
    """Worker responsible for continuous collection across all supported bug bounty platforms."""

    @staticmethod
    async def run_collection_cycle() -> list:
        """Execute data collection across H1, Bugcrowd, Intigriti, YesWeHack."""
        collectors = [
            HackerOneCollector(),
            BugcrowdCollector(),
            IntigritiCollector(),
            YesWeHackCollector(),
        ]

        collected_programs = []
        for collector in collectors:
            try:
                programs = await collector.collect()
                for prog in programs:
                    logger.info("program_collected", platform=collector.platform_name, name=prog.get("name"))
                    collected_programs.append(prog)
            except Exception as e:
                logger.error("collector_failed", platform=collector.platform_name, error=str(e))

        return collected_programs
=======
"""Background worker that runs scheduled collector sweeps.

Not yet implemented — lands in Milestone 5 (Automation), together with Celery + APScheduler wiring.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
