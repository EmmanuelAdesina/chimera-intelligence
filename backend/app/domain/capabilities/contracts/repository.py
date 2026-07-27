"""Capabilities persistence ports."""

from typing import Protocol, runtime_checkable

from app.domain.capabilities.entities.capability import Capability


@runtime_checkable
class CapabilityRepository(Protocol):
    async def save(self, capability: Capability) -> Capability: ...
    async def get(self, key: str) -> Capability | None: ...
    async def list_all(self) -> list[Capability]: ...
