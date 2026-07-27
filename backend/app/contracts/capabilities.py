"""Capability interchange contract — shared between the capabilities domain and the kernel.

This is the only thing the kernel needs to read capability activation state.
It is deliberately a plain, frozen structure so the kernel never imports the
capabilities domain (preserving dependency direction) and workers can refresh an
in-memory cache in O(1) from it.
"""

from typing import Mapping
from uuid import uuid4

from pydantic import BaseModel, Field


CAPABILITY_CHANGED_EVENT = "capability.changed"


class CapabilitySnapshot(BaseModel):
    """An immutable, versioned view of every capability's activation state."""

    capabilities: Mapping[str, bool] = Field(default_factory=dict)
    version: str = Field(default_factory=lambda: str(uuid4()))

    def is_active(self, key: str) -> bool:
        """O(1) read; unknown capabilities default to inactive."""
        return self.capabilities.get(key, False)

    def with_overrides(self, **overrides: bool) -> "CapabilitySnapshot":
        data = dict(self.capabilities)
        data.update(overrides)
        return CapabilitySnapshot(capabilities=data)
