"""Capabilities-domain events."""

from app.contracts.capabilities import CAPABILITY_CHANGED_EVENT, CapabilitySnapshot
from app.contracts.events import Event
from pydantic import Field


class CapabilityChangedEvent(Event):
    """Published whenever persisted capability state changes.

    Carries a full `CapabilitySnapshot` so subscribers (the kernel cache and
    every worker) can refresh in one shot with no database calls.
    """

    event_type: str = CAPABILITY_CHANGED_EVENT
    snapshot: CapabilitySnapshot = Field(default_factory=CapabilitySnapshot)
