"""Tests for collector plugin architecture."""

import pytest

from app.opportunity.collectors import default_registry
from app.opportunity.collectors.hackerone import HackerOneCollector


@pytest.mark.asyncio
async def test_registry_lists_collectors() -> None:
    registry = default_registry()
    names = registry.list_collectors()
    assert "hackerone" in names
    assert "bugcrowd" in names


@pytest.mark.asyncio
async def test_hackerone_returns_programs() -> None:
    collector = HackerOneCollector()
    programs = await collector.collect()
    assert len(programs) == 2
    assert programs[0].platform == "hackerone"
    assert programs[0].name == "Example Corp H1"
