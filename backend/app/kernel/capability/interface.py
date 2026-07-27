"""Capability provider port + in-memory immutable read cache."""

from typing import Protocol, runtime_checkable

from app.contracts.capabilities import CAPABILITY_CHANGED_EVENT, CapabilitySnapshot
from app.contracts.bus import EventBus
from app.contracts.events import Event


@runtime_checkable
class CapabilityProvider(Protocol):
    """The only capability surface the rest of the platform may use."""

    def is_active(self, key: str) -> bool: ...
    def snapshot(self) -> CapabilitySnapshot: ...


class CapabilityRegistry:
    """In-memory, immutable, read-optimized capability cache.

    Holds a single immutable `CapabilitySnapshot`; writes replace it wholesale.
    Reads (`is_active`) are O(1) dict lookups and never touch the database.

    The registry subscribes to `capability.changed` events on the bus and
    refreshes itself from the snapshot carried by each event. It therefore
    depends only on the global `CapabilitySnapshot` interchange contract — never
    on the `capabilities` domain — preserving the dependency direction.
    """

    def __init__(self, bus: EventBus | None = None) -> None:
        self._snapshot: CapabilitySnapshot = CapabilitySnapshot()
        if bus is not None:
            bus.subscribe(CAPABILITY_CHANGED_EVENT, self._on_changed)

    def is_active(self, key: str) -> bool:
        return self._snapshot.is_active(key)

    def snapshot(self) -> CapabilitySnapshot:
        return self._snapshot

    def apply_snapshot(self, snapshot: CapabilitySnapshot) -> None:
        """Replace the cached snapshot (immutable swap)."""
        self._snapshot = snapshot

    async def _on_changed(self, event: Event) -> None:
        # Read the snapshot off the event payload without importing the domain.
        snapshot = getattr(event, "snapshot", None)
        if isinstance(snapshot, CapabilitySnapshot):
            self.apply_snapshot(snapshot)
