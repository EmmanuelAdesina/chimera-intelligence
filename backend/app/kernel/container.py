"""Dependency Injection Container.

Principle 3: No cross dependencies. Everything wired here.
Principle 9: Configuration drives implementation selection.
Principle 11: Hot swappable via config only.
"""

from app.company import DefaultCompanyIntelligence
from app.history import PersistenceBackedHistory
from app.notification import NotifierRegistry, default_registry as default_notifier_registry
from app.opportunity.collectors import CollectorRegistry, default_registry as default_collector_registry
from app.opportunity.monitoring import DefaultChangeDetector
from app.opportunity.ranking import CompositeRanker
from app.opportunity.scope import DefaultScopeParser
from app.infrastructure.cache import MemoryCache, RedisCache
from app.infrastructure.config.interface import Config
from app.infrastructure.events import LocalEventBus
from app.infrastructure.logging.structlog_config import get_logger
from app.infrastructure.persistence import SQLAlchemyPersistence
from app.kernel.capability_registry import InMemoryCapabilityRegistry
from app.portfolio import DefaultPortfolioManager

logger = get_logger(__name__)


class Container:
    """Wires all platform and domain modules."""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.event_bus = LocalEventBus()
        self.capability_registry = InMemoryCapabilityRegistry()
        self.persistence = self._build_persistence()
        self.cache = self._build_cache()
        self.collectors = default_collector_registry()
        self.notifiers = default_notifier_registry()
        self.scope_parser = DefaultScopeParser()
        self.ranker = CompositeRanker()
        self.change_detector = DefaultChangeDetector()
        self.company_intel = DefaultCompanyIntelligence()
        self.history = PersistenceBackedHistory(self.persistence)
        # Compatibility alias; new code must use history.
        self.memory = self.history
        self.portfolio = DefaultPortfolioManager(self.persistence)
        self._wire_event_handlers()
        logger.info("container.initialized")

    def _build_persistence(self):
        provider = self.config.persistence_provider
        if provider == "sqlalchemy":
            return SQLAlchemyPersistence(self.config)
        raise ValueError(f"Unknown persistence provider: {provider}")

    def _build_cache(self):
        provider = self.config.cache_provider
        if provider == "redis":
            return RedisCache(self.config)
        if provider == "memory":
            return MemoryCache()
        raise ValueError(f"Unknown cache provider: {provider}")

    def _wire_event_handlers(self) -> None:
        """Subscribe domain handlers to events."""
        from app.workers.handlers import on_program_collected, on_change_detected, on_high_opportunity
        self.event_bus.subscribe("capability.snapshot.updated", self._refresh_capabilities)
        self.event_bus.subscribe("program.collected", on_program_collected(self))
        self.event_bus.subscribe("change.detected", on_change_detected(self))
        self.event_bus.subscribe("opportunity.high", on_high_opportunity(self))
        logger.info("container.events_wired")

    async def _refresh_capabilities(self, event: object) -> None:
        """Refresh the kernel cache from a generic event payload.

        The kernel deliberately does not import the capabilities domain or its event.
        """
        states = getattr(event, "states", None)
        if isinstance(states, dict) and all(isinstance(key, str) and isinstance(value, bool) for key, value in states.items()):
            self.capability_registry.refresh(states)

    async def close(self) -> None:
        await self.persistence.close()
        await self.cache.close()
        logger.info("container.closed")
