"""Tests for the capability pattern: domain publishes, kernel cache refreshes.

The kernel's ``CapabilityRegistry`` must NOT import the ``capabilities`` domain.
It refreshes its in-memory, immutable snapshot from ``capability.changed`` bus
events published by ``DefaultCapabilityStore``. Runtime checks are O(1) and
involve no database calls on the read path.
"""

import pytest

from app.contracts.capabilities import CapabilitySnapshot
from app.kernel.capability.interface import CapabilityRegistry
from app.infrastructure.events import LocalEventBus


def test_unknown_capability_defaults_inactive() -> None:
    registry = CapabilityRegistry()
    assert registry.is_active("does.not.exist") is False
    assert isinstance(registry.snapshot(), CapabilitySnapshot)


def test_apply_snapshot_is_immutable_swap() -> None:
    registry = CapabilityRegistry()
    registry.apply_snapshot(CapabilitySnapshot(capabilities={"a": True}))
    assert registry.is_active("a") is True
    registry.apply_snapshot(CapabilitySnapshot(capabilities={"a": False, "b": True}))
    assert registry.is_active("a") is False
    assert registry.is_active("b") is True


@pytest.mark.asyncio
async def test_kernel_cache_refreshes_from_domain_event(container) -> None:
    # The kernel cache (container.capabilities) subscribes to capability.changed.
    assert container.capabilities.is_active("collectors.github") is False

    # Persisted toggle in the capabilities domain publishes a snapshot on the bus.
    await container.capability_store.set_active("collectors.github", True)

    # The kernel cache refreshed WITHOUT importing the capabilities domain.
    assert container.capabilities.is_active("collectors.github") is True


def test_kernel_has_no_import_of_capabilities_domain() -> None:
    """Architectural invariant: kernel capability module must not import the domain."""
    import inspect

    from app.kernel.capability import interface as kci

    src = inspect.getsource(kci)
    assert "app.domain.capabilities" not in src
