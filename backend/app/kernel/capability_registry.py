"""Read-optimized kernel contract for runtime capability checks.

The kernel owns this protocol and cache, but never imports the capabilities domain.
Capability state arrives through events or snapshots supplied by the composition root.
"""
from collections.abc import Mapping
from types import MappingProxyType
from typing import Protocol

class CapabilityProvider(Protocol):
    """Supplies an immutable activation snapshot from outside the kernel."""
    def snapshot(self) -> Mapping[str, bool]: ...

class CapabilityRegistry(Protocol):
    def is_enabled(self, capability: str) -> bool: ...
    def refresh(self, states: Mapping[str, bool]) -> None: ...

class InMemoryCapabilityRegistry:
    """Stateless-process, copy-on-write capability cache with O(1) reads."""
    def __init__(self) -> None:
        self._states: Mapping[str, bool] = MappingProxyType({})
    def is_enabled(self, capability: str) -> bool:
        return self._states.get(capability, False)
    def refresh(self, states: Mapping[str, bool]) -> None:
        self._states = MappingProxyType(dict(states))
