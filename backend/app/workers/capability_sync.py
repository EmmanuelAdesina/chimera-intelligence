"""Worker-local capability cache synchronization.

Each worker process keeps its own in-memory, read-optimized `CapabilityRegistry`
and refreshes it from `capability.changed` events. Runtime capability checks in
the hot path are then O(1) dict lookups with no database calls and no dependency
on the `capabilities` domain.

In V1 (local bus) this refreshes within a single process. With a distributed bus
(Redis/Kafka), capability.changed propagates to every worker so all caches stay
in sync across thousands of workers.
"""

from app.application.handlers.capability_changed_handler import make_local_cache_refresher
from app.contracts.capabilities import CAPABILITY_CHANGED_EVENT
from app.kernel.capability.interface import CapabilityRegistry
from app.kernel.container import Container


def attach_capability_cache(container: Container) -> CapabilityRegistry:
    """Ensure the worker's capability cache refreshes on capability.changed.

    The container's `CapabilityRegistry` already self-subscribes in its
    constructor; this also installs the explicit refresher handler so the
    worker refresh path is explicit and observable.
    """
    registry = container.capabilities
    container.event_bus.subscribe(
        CAPABILITY_CHANGED_EVENT, make_local_cache_refresher(registry)
    )
    return registry
