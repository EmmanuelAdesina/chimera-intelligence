"""Global event envelope and trace context.

Domain-specific event payloads live in `domain/<name>/contracts/events.py`.
This module owns only the envelope that every event shares.
"""

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class TraceContext(BaseModel):
    """Distributed-trace metadata threaded through every event/command."""

    trace_id: str = Field(default_factory=lambda: str(uuid4()))
    span_id: str = Field(default_factory=lambda: str(uuid4()))
    correlation_id: str | None = None
    source: str = "chimera"


class Event(BaseModel):
    """Base event envelope with observability metadata.

    Concrete events subclass this and set ``event_type`` plus their payload.
    """

    event_id: str = Field(default_factory=lambda: str(uuid4()))
    trace: TraceContext = Field(default_factory=TraceContext)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    event_type: str
    payload: dict[str, Any] = Field(default_factory=dict)

    def derived(self, **overrides: Any) -> "Event":
        """Create a child event that inherits the trace context."""
        data = self.model_dump()
        data["trace"] = self.trace.model_dump()
        data.update(overrides)
        return self.__class__.model_validate(data)
