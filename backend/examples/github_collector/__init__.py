"""Reference drop-in collector plugin.

This is the worked example for the Constitution's extensibility rule:

    Adding a feature should mean: Create package -> Register -> Configure -> Done

To ship a real collector as an external package, you would:

1. Create a package like this one implementing the global ``Collector`` port.
2. Declare an entry point so the kernel discovers it on startup::

       [project.entry-points."chimera.plugins"]
       github_collector = "github_collector:plugin_factory"

3. Install the package and restart. No edits to Opportunity, Search, Workers,
   API, or Platform are required — the entry-point factory below receives the
   kernel and registers the collector with the collector registry itself.

This package is intentionally dependency-free and returns mock data so the
pattern is demonstrable without network access.
"""

from typing import Any

from app.contracts.collectors import Collector
from app.domain.opportunity.entities.program import Program
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class GitHubCollector(Collector):
    """Example collector for GitHub-managed bounty programs."""

    platform_name = "github"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def collect(self) -> list[Program]:
        logger.info("collector.github.start")
        programs = [
            Program(
                name="Acme GitHub Security",
                platform="github",
                url="https://github.com/acme/security",
                status="active",
                reward_min=0.0,
                reward_max=0.0,
                automation_policy={"tier": "A"},
            )
        ]
        logger.info("collector.github.complete", count=len(programs))
        return programs


def plugin_factory(kernel: Any) -> type[Collector]:
    """Entry-point factory: register this collector with the kernel's registry.

    The kernel calls this on startup (discovered via the ``chimera.plugins``
    entry-point group). Returning the class lets callers inspect what loaded.
    """
    kernel.collectors.register("github", GitHubCollector)
    logger.info("github_collector.registered")
    return GitHubCollector
