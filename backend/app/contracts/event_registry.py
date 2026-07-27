"""Event-type registry — maps event_type strings to their typed event classes.

Required for distributed buses (Redis Pub/Sub, Kafka, etc.) to reconstruct a
strongly-typed event from a wire payload. New event types register here.

Contracts only (no application/infrastructure), so this is safe to import
anywhere.
"""

from app.contracts.events import Event
from app.domain.capabilities.contracts.events import CapabilityChangedEvent
from app.domain.opportunity.contracts.events import (
    ChangeDetectedEvent,
    HighOpportunityDetectedEvent,
    ProgramCollectedEvent,
    RankingCalculatedEvent,
    ScopeNormalizedEvent,
)

# event_type -> event class
EVENT_TYPES: dict[str, type[Event]] = {
    cls.model_fields["event_type"].default: cls  # type: ignore[index]
    for cls in (
        ProgramCollectedEvent,
        ScopeNormalizedEvent,
        ChangeDetectedEvent,
        RankingCalculatedEvent,
        HighOpportunityDetectedEvent,
        CapabilityChangedEvent,
    )
}


def event_class_for(event_type: str) -> type[Event] | None:
    """Return the typed event class for an event_type, or None if unknown."""
    return EVENT_TYPES.get(event_type)


def register_event_type(event_type: str, cls: type[Event]) -> None:
    """Register an additional event type (for plugins / new domains)."""
    EVENT_TYPES[event_type] = cls
