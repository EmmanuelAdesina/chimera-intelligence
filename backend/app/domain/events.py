"""Cross-domain event contracts; events carry facts, never business services."""
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4
from pydantic import BaseModel, Field
from app.domain.entities import NotificationMessage, Program, RankingResult, ScopeAsset

class Event(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid4()))
    trace_id: str = Field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    event_type: str
    payload: dict[str, Any] = Field(default_factory=dict)
class ProgramCollectedEvent(Event):
    event_type: str = "program.collected"
    program: Program
    raw_data: dict[str, Any] = Field(default_factory=dict)
class ScopeNormalizedEvent(Event):
    event_type: str = "scope.normalized"
    program_id: int
    scopes: list[ScopeAsset]
class ChangeDetectedEvent(Event):
    event_type: str = "change.detected"
    program_id: int
    change_type: str
    old_value: Any = None
    new_value: Any = None
    description: str = ""
class RankingCalculatedEvent(Event):
    event_type: str = "ranking.calculated"
    program_id: int
    ranking: RankingResult
class HighOpportunityDetectedEvent(Event):
    event_type: str = "opportunity.high"
    program_id: int
    score: float
    reasons: list[str] = Field(default_factory=list)
class NotificationRequestedEvent(Event):
    event_type: str = "notification.requested"
    message: NotificationMessage
