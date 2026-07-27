"""Tests for application commands (collection, scope-change detection)."""

import pytest

from app.application.commands import collect_programs, detect_scope_changes
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.services.change_detector import DefaultChangeDetector


@pytest.mark.asyncio
async def test_collect_programs_publishes_events(container) -> None:
    result = await collect_programs(collectors=container.collectors, event_bus=container.event_bus)
    assert result["status"] == "success"
    assert result["programs"] == 3  # hackerone(2) + bugcrowd(1)


@pytest.mark.asyncio
async def test_detect_scope_changes_publishes(container) -> None:
    old = [ScopeAsset(program_id=1, asset_type="domain", value="a.com")]
    new = [ScopeAsset(program_id=1, asset_type="domain", value="b.com")]
    result = await detect_scope_changes(
        change_detector=DefaultChangeDetector(),
        event_bus=container.event_bus,
        program_id=1,
        old=old,
        new=new,
    )
    assert result["changes"] == 2
