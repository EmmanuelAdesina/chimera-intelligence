"""Tests for the DI container (composition root)."""

import pytest

from app.kernel.container import Container


@pytest.mark.asyncio
async def test_container_has_core_services(container: Container) -> None:
    # infrastructure + plugin registries
    assert container.event_bus is not None
    assert container.sessions is not None
    assert container.cache is not None
    assert container.collectors is not None
    assert container.notifiers is not None

    # repositories (one per aggregate)
    assert container.program_repo is not None
    assert container.knowledge is not None
    assert container.capability_repo is not None

    # domain + application services
    assert container.ranker is not None
    assert container.history is not None
    assert container.portfolio is not None
    assert container.evidence_recorder is not None
    assert container.capability_store is not None

    # kernel capability read cache
    assert container.capabilities is not None


@pytest.mark.asyncio
async def test_portfolio_roundtrip(container: Container) -> None:
    from app.domain.portfolio.entities.portfolio_entry import PortfolioEntry

    saved = await container.portfolio.add(
        PortfolioEntry(program_id=1, status="watchlist", priority=95.0)
    )
    assert saved.id is not None
    entries = await container.portfolio.list_by_status("watchlist")
    assert len(entries) == 1
    assert entries[0].priority == 95.0
