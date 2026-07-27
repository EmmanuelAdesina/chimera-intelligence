"""Capabilities domain — owns PERSISTED feature-toggle / activation state.

This is the business domain that persists which capabilities are on or off.
It publishes a `CapabilitySnapshot` (via the event bus) whenever state changes.
The kernel reads snapshots through its own `CapabilityProvider` interface and
NEVER imports this domain.
"""

from app.domain.capabilities.entities.capability import Capability

__all__ = ["Capability"]
