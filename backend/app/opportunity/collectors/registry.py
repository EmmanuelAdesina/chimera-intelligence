"""Collector registry.

Principle 9: Configuration over hardcoding.
Principle 16: New collectors are drop-in.
"""

from typing import Type

from app.opportunity.collectors.interface import Collector
from app.platform.logging.structlog_config import get_logger

logger = get_logger(__name__)


class CollectorRegistry:
    """Manages collector plugins."""

    def __init__(self) -> None:
        self._collectors: dict[str, Type[Collector]] = {}

    def register(self, name: str, collector_class: Type[Collector]) -> None:
        self._collectors[name] = collector_class
        logger.info("collector.registered", name=name)

    def build(self, name: str, config: dict | None = None) -> Collector:
        cls = self._collectors.get(name)
        if not cls:
            raise KeyError(f"Collector '{name}' not registered")
        return cls(config or {})

    def list_collectors(self) -> list[str]:
        return list(self._collectors.keys())


def default_registry() -> CollectorRegistry:
    """Factory: pre-configured registry with all built-in collectors."""
    from app.opportunity.collectors.hackerone import HackerOneCollector
    from app.opportunity.collectors.bugcrowd import BugcrowdCollector
    from app.opportunity.collectors.intigriti import IntigritiCollector
    from app.opportunity.collectors.yeswehack import YesWeHackCollector

    registry = CollectorRegistry()
    registry.register("hackerone", HackerOneCollector)
    registry.register("bugcrowd", BugcrowdCollector)
    registry.register("intigriti", IntigritiCollector)
    registry.register("yeswehack", YesWeHackCollector)
    return registry
