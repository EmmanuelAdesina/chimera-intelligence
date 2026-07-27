"""Self-discovering collector plugin registry.

A collector package only needs to expose a concrete class with ``platform_name`` and
``collect``. It is discovered at startup; no central registration edit is required.
"""
from importlib import import_module
from inspect import getmembers, isclass
from pkgutil import iter_modules
from typing import Any

from app.infrastructure.logging.structlog_config import get_logger
from app.opportunity.collectors.interface import Collector

logger = get_logger(__name__)


class CollectorRegistry:
    def __init__(self) -> None:
        self._collectors: dict[str, type[Any]] = {}

    def register(self, name: str, collector_class: type[Any]) -> None:
        if name in self._collectors:
            raise ValueError(f"Collector already registered: {name}")
        self._collectors[name] = collector_class
        logger.info("collector.registered", name=name)

    def discover(self) -> None:
        """Load collector modules and register their concrete collector classes."""
        package = import_module("app.opportunity.collectors")
        excluded = {"interface", "registry"}
        for module_info in iter_modules(package.__path__):
            if module_info.name.startswith("_") or module_info.name in excluded:
                continue
            module = import_module(f"{package.__name__}.{module_info.name}")
            for _, candidate in getmembers(module, isclass):
                name = getattr(candidate, "platform_name", None)
                if candidate.__module__ == module.__name__ and isinstance(name, str):
                    self.register(name, candidate)

    def build(self, name: str, config: dict[str, Any] | None = None) -> Collector:
        try:
            return self._collectors[name](config or {})
        except KeyError as exc:
            raise KeyError(f"Collector '{name}' not registered") from exc

    def list_collectors(self) -> list[str]:
        return sorted(self._collectors)


def default_registry() -> CollectorRegistry:
    registry = CollectorRegistry()
    registry.discover()
    return registry
