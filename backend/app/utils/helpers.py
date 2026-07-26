"""Small, generic, dependency-free helper functions.

Deliberately minimal in Milestone 1. This module is meant to grow
organically as later milestones need shared utilities — resist the
urge to pre-build helpers for features that don't exist yet.
"""

from __future__ import annotations

from datetime import UTC, datetime


def utcnow() -> datetime:
    """Timezone-aware current UTC timestamp.

    Prefer this over `datetime.utcnow()` (naive, deprecated) or
    `datetime.now()` (local-timezone footgun) everywhere in the app.
    """
    return datetime.now(UTC)


def truncate(text: str, max_length: int, *, suffix: str = "…") -> str:
    """Truncate `text` to at most `max_length` characters.

    Used anywhere user-facing text needs a length cap — e.g. later,
    notification message bodies. Appends `suffix` only when truncation
    actually happens, so short text is never altered.
    """
    if max_length <= 0:
        return ""
    if len(text) <= max_length:
        return text
    if len(suffix) >= max_length:
        return suffix[:max_length]
    return text[: max_length - len(suffix)].rstrip() + suffix


def clamp(value: float, low: float, high: float) -> float:
    """Clamp `value` into the inclusive range [low, high].

    Useful later for keeping computed scores (e.g. opportunity scores)
    within a fixed display range regardless of raw factor math.
    """
    return max(low, min(high, value))
