"""Opportunity-domain contracts: events and persistence/query ports.

Contracts live close to the domain that owns them. Infrastructure adapters
implement these ports; the application layer consumes them.
"""

from app.domain.opportunity.contracts.events import (
    ProgramCollectedEvent,
    ScopeNormalizedEvent,
    ChangeDetectedEvent,
    RankingCalculatedEvent,
    HighOpportunityDetectedEvent,
)
from app.domain.opportunity.contracts.repository import (
    ProgramRepository,
    ScopeRepository,
    RankingRepository,
)

__all__ = [
    "ProgramCollectedEvent",
    "ScopeNormalizedEvent",
    "ChangeDetectedEvent",
    "RankingCalculatedEvent",
    "HighOpportunityDetectedEvent",
    "ProgramRepository",
    "ScopeRepository",
    "RankingRepository",
]
