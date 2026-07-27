"""Events published by the capabilities domain after persisted state changes."""
from pydantic import Field
from app.domain.events import Event

class CapabilitySnapshotUpdated(Event):
    event_type: str = "capability.snapshot.updated"
    states: dict[str, bool] = Field(default_factory=dict)
