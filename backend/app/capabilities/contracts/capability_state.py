"""Persisted capability-state contract owned by the capabilities domain."""
from datetime import datetime, timezone
from pydantic import BaseModel, Field
class CapabilityState(BaseModel):
    name: str
    enabled: bool
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
