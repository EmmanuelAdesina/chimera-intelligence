"""Capability entity — a persisted feature toggle."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class Capability(BaseModel):
    """A single persisted capability flag with optional configuration.

    Persisted here (in the capabilities domain) rather than in the kernel, so
    the kernel remains stateless and infrastructure-oriented.
    """

    key: str
    name: str
    active: bool = False
    config: dict[str, Any] = Field(default_factory=dict)
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
