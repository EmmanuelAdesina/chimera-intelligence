"""Unit tests for generic helper functions."""

from __future__ import annotations

from datetime import UTC, datetime

from app.utils.helpers import clamp, truncate, utcnow


def test_utcnow_is_timezone_aware() -> None:
    now = utcnow()
    assert now.tzinfo is not None
    assert now.tzinfo == UTC


def test_utcnow_is_close_to_real_time() -> None:
    delta = abs((utcnow() - datetime.now(UTC)).total_seconds())
    assert delta < 1


def test_truncate_leaves_short_text_unchanged() -> None:
    assert truncate("hello", 10) == "hello"


def test_truncate_cuts_long_text_and_adds_suffix() -> None:
    result = truncate("this is a long sentence", 10)
    assert len(result) == 10
    assert result.endswith("…")


def test_truncate_zero_length_returns_empty() -> None:
    assert truncate("anything", 0) == ""


def test_clamp_within_range_unchanged() -> None:
    assert clamp(5, 0, 10) == 5


def test_clamp_below_range() -> None:
    assert clamp(-5, 0, 10) == 0


def test_clamp_above_range() -> None:
    assert clamp(15, 0, 10) == 10
