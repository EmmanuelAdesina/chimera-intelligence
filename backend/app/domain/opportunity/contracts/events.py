"""Opportunity-domain events.

Built on the global `Event` envelope. Only the opportunity-relevant payloads
live here.
"""

from typing import Any

from pydantic import Field

from app.contracts.events import Event
from app.domain.opportunity.entities.program import Program
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.value_objects.ranking_result import RankingResult


class ProgramCollectedEvent(Event):
    """A collector finished producing a program."""

    event_type: str = "program.collected"
    program: Program
    raw_data: dict[str, Any] = Field(default_factory=dict)


class ScopeNormalizedEvent(Event):
    """Raw scope was parsed into typed assets."""

    event_type: str = "scope.normalized"
    program_id: int
    scopes: list[ScopeAsset]


class ChangeDetectedEvent(Event):
    """A change between two program snapshots was detected."""

    event_type: str = "change.detected"
    program_id: int
    change_type: str
    old_value: Any = None
    new_value: Any = None
    description: str = ""


class RankingCalculatedEvent(Event):
    """An opportunity ranking was computed."""

    event_type: str = "ranking.calculated"
    program_id: int
    ranking: RankingResult


class HighOpportunityDetectedEvent(Event):
    """A program exceeded the high-opportunity threshold."""

    event_type: str = "opportunity.high"
    program_id: int
    score: float
    reasons: list[str] = Field(default_factory=list)
