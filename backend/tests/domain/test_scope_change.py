"""Tests for the scope change detector (pure domain service)."""

from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.services.change_detector import DefaultChangeDetector


def test_detect_added_and_removed() -> None:
    detector = DefaultChangeDetector()
    old = [ScopeAsset(program_id=1, asset_type="domain", value="a.com")]
    new = [ScopeAsset(program_id=1, asset_type="domain", value="b.com")]
    events = detector.detect_scope_changes(1, old, new)
    types = sorted(e.change_type for e in events)
    assert types == ["scope_added", "scope_removed"]
