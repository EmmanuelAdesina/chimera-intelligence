"""Event contracts.

Principle 4: Event-driven architecture.
Principle 15: Every decision observable via events.
"""

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field

from app.platform.contracts.models import Program, ScopeAsset, RankingResult


class Event(BaseModel):
    """Base event with observability metadata."""

    event_id: str = Field(default_factory=lambda: str(uuid4()))
    trace_id: str = Field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    event_type: str
    payload: dict[str, Any] = Field(default_factory=dict)


class ProgramCollectedEvent(Event):
    """Published when a collector finishes."""

    event_type: str = "program.collected"
    program: Program
    raw_data: dict[str, Any] = Field(default_factory=dict)


class ScopeNormalizedEvent(Event):
    """Published when scope is parsed."""

    event_type: str = "scope.normalized"
    program_id: int
    scopes: list[ScopeAsset]


class ChangeDetectedEvent(Event):
    """Published when a change is detected."""

    event_type: str = "change.detected"
    program_id: int
    change_type: str
    old_value: Any = None
    new_value: Any = None
    description: str = ""


class RankingCalculatedEvent(Event):
    """Published when ranking is computed."""

    event_type: str = "ranking.calculated"
    program_id: int
    ranking: RankingResult


class HighOpportunityDetectedEvent(Event):
    """Published when a program exceeds the opportunity threshold."""

    event_type: str = "opportunity.high"
    program_id: int
    score: float
    reasons: list[str] = Field(default_factory=list)


class NotificationRequestedEvent(Event):
    """Published when a notification should be dispatched."""

    event_type: str = "notification.requested"
    message: NotificationMessage  # Forward ref handled by pydantic
