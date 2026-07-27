"""Collector registry — manages collector plugins."""

from typing import Any, Type

from app.contracts.collectors import Collector, CollectorRegistryPort
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class CollectorRegistry(CollectorRegistryPort):
    """Registry of available collectors, resolved by name at runtime."""

    def __init__(self) -> None:
        self._collectors: dict[str, Type[Collector]] = {}

    def register(self, name: str, collector: Type[Collector] | Collector) -> None:
        if isinstance(collector, type):
            self._collectors[name] = collector
        else:  # allow pre-built instances via a tiny wrapper
            instance = collector
            self._collectors[name] = type(  # type: ignore[assignment]
                f"{name}Instance",
                (),
                {"platform_name": instance.platform_name, "collect": instance.collect},
            )
        logger.info("collector.registered", name=name)

    def build(self, name: str, config: dict[str, Any] | None = None) -> Collector:
        cls = self._collectors.get(name)
        if not cls:
            raise KeyError(f"Collector '{name}' not registered")
        return cls(config or {})

    def list_collectors(self) -> list[str]:
        return list(self._collectors.keys())


def default_registry() -> CollectorRegistry:
    """Factory: pre-configured registry with all built-in collectors."""
    from app.collectors.hackerone import HackerOneCollector
    from app.collectors.bugcrowd import BugcrowdCollector
    from app.collectors.intigriti import IntigritiCollector
    from app.collectors.yeswehack import YesWeHackCollector

    registry = CollectorRegistry()
    registry.register("hackerone", HackerOneCollector)
    registry.register("bugcrowd", BugcrowdCollector)
    registry.register("intigriti", IntigritiCollector)
    registry.register("yeswehack", YesWeHackCollector)
    return registry
