"""Handler: capability.changed -> refresh a worker-local O(1) capability cache.

This demonstrates the scalability pattern: every worker keeps its own immutable
`CapabilitySnapshot` cache and refreshes it from capability.changed events.
Runtime capability checks are then O(1) dict lookups with zero database calls
and zero dependency on the `capabilities` domain from the hot path.
"""

from app.contracts.capabilities import CapabilitySnapshot
from app.contracts.bus import Handler
from app.contracts.events import Event
from app.kernel.capability.interface import CapabilityRegistry
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


def make_local_cache_refresher(registry: CapabilityRegistry) -> Handler:
    """Return a handler that swaps the registry's cached snapshot on change."""

    async def handler(event: Event) -> None:
        snapshot = getattr(event, "snapshot", None)
        if isinstance(snapshot, CapabilitySnapshot):
            registry.apply_snapshot(snapshot)
            logger.info("handler.capability_changed", version=snapshot.version, count=len(snapshot.capabilities))

    return handler
