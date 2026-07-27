"""Dependency-injection container — the composition root.

The kernel wires infrastructure adapters to domain/application ports. It holds
references to wired services (DI), but owns NO persisted business state.
Capabilities, for example, are owned by the `capabilities` domain; the kernel
only caches a read-only snapshot via `CapabilityRegistry`.
"""

from app.application.handlers import (
    make_collect_programs_handler,
    make_detect_scope_changes_handler,
    make_opportunity_high_handler,
)
from app.application.services import (
    DefaultCompanyIntelligence,
    DefaultEvidenceRecorder,
    DefaultInsightEngine,
    DefaultPortfolioManager,
    DefaultRecommendationEngine,
    PersistenceBackedHistory,
)
from app.collectors import default_registry as default_collector_registry
from app.contracts.bus import EventBus
from app.domain.capabilities.impl import DefaultCapabilityStore
from app.domain.opportunity.services.change_detector import DefaultChangeDetector
from app.domain.opportunity.services.ranking.composite_ranker import CompositeRanker
from app.domain.opportunity.services.scope_parser import DefaultScopeParser
from app.infrastructure.cache import MemoryCache, RedisCache
from app.infrastructure.config.interface import Config
from app.infrastructure.events import LocalEventBus
from app.infrastructure.logging import get_logger
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.repositories import (
    SqlAlchemyCapabilityRepository,
    SqlAlchemyCompanyRepository,
    SqlAlchemyEvidenceRepository,
    SqlAlchemyHistoryRepository,
    SqlAlchemyKnowledgeRepository,
    SqlAlchemyPortfolioRepository,
    SqlAlchemyProgramRepository,
    SqlAlchemyRankingRepository,
    SqlAlchemyScopeRepository,
)
from app.infrastructure.persistence.sqlalchemy.session import SQLAlchemySessionProvider
from app.kernel.capability.interface import CapabilityRegistry
from app.kernel.dispatcher import Dispatcher
from app.kernel.registry import DefaultModuleRegistry
from app.kernel.registry.plugin_loader import install_discovered
from app.notification import default_registry as default_notifier_registry

logger = get_logger(__name__)


class Container:
    """Wires all platform and domain modules (composition root)."""

    def __init__(self, config: Config) -> None:
        self.config = config

        # --- module registry: discovers drop-in plugins via entry points ---
        # Built-in features are wired below; external packages register through
        # the `chimera.plugins` entry-point group and are discovered here, so
        # adding a feature = "drop package, register, restart".
        self.registry = DefaultModuleRegistry()
        installed = install_discovered(self.registry)
        if installed:
            logger.info("container.plugins_loaded", plugins=installed)

        # --- infrastructure ---
        self.event_bus: EventBus = self._build_event_bus()
        self.sessions: SessionProvider = SQLAlchemySessionProvider(config)
        self.cache = self._build_cache()

        # --- plugin registries ---
        self.collectors = default_collector_registry()
        self.notifiers = default_notifier_registry()

        # --- repositories (infrastructure adapters implementing domain ports) ---
        self.program_repo = SqlAlchemyProgramRepository(self.sessions)
        self.scope_repo = SqlAlchemyScopeRepository(self.sessions)
        self.company_repo = SqlAlchemyCompanyRepository(self.sessions)
        self.ranking_repo = SqlAlchemyRankingRepository(self.sessions)
        self.portfolio_repo = SqlAlchemyPortfolioRepository(self.sessions)
        self.history_repo = SqlAlchemyHistoryRepository(self.sessions)
        self.evidence_repo = SqlAlchemyEvidenceRepository(self.sessions)
        self.capability_repo = SqlAlchemyCapabilityRepository(self.sessions)
        self.knowledge = SqlAlchemyKnowledgeRepository(self.sessions)

        # --- domain services (pure logic) ---
        self.ranker = CompositeRanker()
        self.scope_parser = DefaultScopeParser()
        self.change_detector = DefaultChangeDetector()

        # --- application services (default port implementations) ---
        self.company_intel = DefaultCompanyIntelligence(self.company_repo)
        self.history = PersistenceBackedHistory(self.history_repo)
        self.portfolio = DefaultPortfolioManager(self.portfolio_repo)
        self.evidence_recorder = DefaultEvidenceRecorder(self.evidence_repo)
        self.insight_engine = DefaultInsightEngine(self.knowledge)
        self.recommendation_engine = DefaultRecommendationEngine()
        self.capability_store = DefaultCapabilityStore(self.capability_repo, self.event_bus)

        # --- kernel capability read cache (subscribes to capability.changed) ---
        self.capabilities = CapabilityRegistry(self.event_bus)

        # --- dispatcher + event handler wiring ---
        self.dispatcher = Dispatcher()
        self._wire_handlers()
        logger.info("container.initialized")

    # -- builders --
    def _build_event_bus(self) -> EventBus:
        provider = self.config.event_bus_provider
        if provider == "local":
            return LocalEventBus()
        raise ValueError(f"Unknown event bus provider: {provider}")

    def _build_cache(self):
        provider = self.config.cache_provider
        if provider == "redis":
            return RedisCache(self.config)
        if provider == "memory":
            return MemoryCache()
        raise ValueError(f"Unknown cache provider: {provider}")

    def _wire_handlers(self) -> None:
        self.event_bus.subscribe("program.collected", make_collect_programs_handler(self))
        self.event_bus.subscribe("change.detected", make_detect_scope_changes_handler(self))
        self.event_bus.subscribe("opportunity.high", make_opportunity_high_handler(self))
        logger.info("container.events_wired")

    async def close(self) -> None:
        await self.sessions.dispose()
        await self.cache.close()
        logger.info("container.closed")
