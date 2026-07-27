"""Default capability store.

Owns PERSISTED capability state (via a CapabilityRepository) and publishes a
full `CapabilitySnapshot` on every change so the kernel cache and every worker
can refresh locally without touching the database.
"""

from app.contracts.bus import EventBus
from app.contracts.capabilities import CapabilitySnapshot
from app.contracts.events import TraceContext
from app.domain.capabilities.contracts.events import CapabilityChangedEvent
from app.domain.capabilities.contracts.repository import CapabilityRepository
from app.domain.capabilities.contracts.services import CapabilityStore
from app.domain.capabilities.entities.capability import Capability


class DefaultCapabilityStore:
    """Persisted capability state owner + snapshot publisher."""

    def __init__(self, repository: CapabilityRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._bus = event_bus

    async def get(self, key: str) -> Capability | None:
        return await self._repository.get(key)

    async def set_active(self, key: str, active: bool) -> Capability:
        existing = await self._repository.get(key)
        capability = existing or Capability(key=key, name=key)
        capability.active = active
        saved = await self._repository.save(capability)
        await self._publish_snapshot()
        return saved

    async def list_all(self) -> list[Capability]:
        return await self._repository.list_all()

    async def snapshot(self) -> CapabilitySnapshot:
        all_caps = await self._repository.list_all()
        return CapabilitySnapshot(capabilities={c.key: c.active for c in all_caps})

    async def _publish_snapshot(self) -> None:
        snapshot = await self.snapshot()
        await self._bus.publish(CapabilityChangedEvent(
            trace=TraceContext(source="capabilities"),
            snapshot=snapshot,
        ))
