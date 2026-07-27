"""Kernel capability discovery — read-optimized, in-memory, non-persisted.

The kernel owns ONLY the read path: a `CapabilityProvider` port and an immutable
snapshot cache. It never imports the `capabilities` domain. Persisted activation
state is owned by that domain; it publishes `CapabilitySnapshot`s on the bus,
and this cache refreshes from them so runtime checks are O(1) with no DB calls.
"""

from app.kernel.capability.interface import (
    CapabilityProvider,
    CapabilityRegistry,
)

__all__ = ["CapabilityProvider", "CapabilityRegistry"]
