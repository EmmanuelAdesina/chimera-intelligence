"""Capabilities-domain service port — the persisted state owner."""

from typing import Protocol, runtime_checkable

from app.contracts.capabilities import CapabilitySnapshot
from app.domain.capabilities.entities.capability import Capability


@runtime_checkable
class CapabilityStore(Protocol):
    """Owns persisted capability state and publishes snapshots on change."""

    async def get(self, key: str) -> Capability | None: ...
    async def set_active(self, key: str, active: bool) -> Capability: ...
    async def list_all(self) -> list[Capability]: ...
    async def snapshot(self) -> CapabilitySnapshot: ...
