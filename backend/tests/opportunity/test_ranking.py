"""Tests for ranking engine."""

import pytest

from app.opportunity.ranking import CompositeRanker
from app.opportunity.ranking.factors import reward_potential, scope_size
from app.platform.contracts.models import Program, ScopeAsset


def test_reward_potential_high() -> None:
    score, reason = reward_potential(25000, 1000)
    assert score == 30.0
    assert "High rewards" in (reason or "")


def test_scope_size_with_api_bonus() -> None:
    scopes = [
        ScopeAsset(program_id=1, asset_type="domain", value="a.com"),
        ScopeAsset(program_id=1, asset_type="api", value="api.a.com"),
    ]
    score, reason = scope_size(scopes)
    assert score > 5.0
    assert reason is not None


@pytest.mark.asyncio
async def test_composite_ranker() -> None:
    ranker = CompositeRanker()
    program = Program(name="Test", platform="h1", url="https://test.com", reward_max=20000)
    scopes = [ScopeAsset(program_id=1, asset_type="domain", value="test.com")]
    result = await ranker.rank(program, scopes)
    assert 0 <= result.score <= 100
    assert result.priority in ("low", "medium", "high", "critical")
