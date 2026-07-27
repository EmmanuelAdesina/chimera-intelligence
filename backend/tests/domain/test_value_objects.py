"""Tests for shared + opportunity value objects."""

import pytest
from pydantic import ValidationError

from app.domain.opportunity.value_objects.ranking_result import RankingResult
from app.domain.opportunity.value_objects.reward_range import RewardRange
from app.domain.shared.value_objects.identifier import Identifier
from app.domain.shared.value_objects.timestamp import Timestamp


def test_reward_range_peak_and_monetary() -> None:
    r = RewardRange(min=500.0, max=15000.0)
    assert r.peak == 15000.0
    assert r.is_monetary is True

    vdp = RewardRange()
    assert vdp.peak == 0.0
    assert vdp.is_monetary is False


def test_reward_range_rejects_inverted_bounds() -> None:
    with pytest.raises(ValidationError):
        RewardRange(min=1000.0, max=100.0)


def test_ranking_result_high_threshold() -> None:
    high = RankingResult(program_id=1, score=80.0, priority="high")
    low = RankingResult(program_id=2, score=40.0, priority="medium")
    assert high.is_high is True
    assert low.is_high is False


def test_identifier_equality_and_unassigned() -> None:
    a = Identifier(5)
    b = Identifier(5)
    unassigned = Identifier()
    assert a == b
    assert a.is_assigned is True
    assert unassigned.is_assigned is False
    assert Identifier() != a


def test_timestamp_normalizes_naive_to_utc() -> None:
    from datetime import datetime

    ts = Timestamp(datetime(2024, 1, 1, 0, 0, 0))
    assert ts.value.tzinfo is not None
    assert ts == Timestamp(datetime(2024, 1, 1, 0, 0, 0))
