"""Tests for the capability cold-start seeding (kernel read-cache correctness)."""

import pytest

from app.contracts.capabilities import CapabilitySnapshot


@pytest.mark.asyncio
async def test_startup_seeds_cache_from_persisted_state(container) -> None:
    # Persist a capability (this also publishes a snapshot to the live cache).
    await container.capability_store.set_active("feature.cold", True)
    assert container.capabilities.is_active("feature.cold") is True

    # Simulate a restart: wipe the in-memory read cache.
    container.capabilities.apply_snapshot(CapabilitySnapshot())
    assert container.capabilities.is_active("feature.cold") is False

    # Cold-start seeding reloads the snapshot from persisted state — without
    # the kernel importing the capabilities domain.
    await container.startup()
    assert container.capabilities.is_active("feature.cold") is True
