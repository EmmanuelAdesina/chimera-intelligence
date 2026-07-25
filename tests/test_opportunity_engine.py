"""Tests for Opportunity Engine components."""

import pytest
from backend.app.opportunity_engine.collectors import HackerOneCollector, BugcrowdCollector, IntigritiCollector, YesWeHackCollector
from backend.app.opportunity_engine.parser.scope_parser import ScopeParser
from backend.app.opportunity_engine.ranking.scoring import OpportunityScorer
from backend.app.opportunity_engine.monitoring.change_detector import ChangeDetector


@pytest.mark.asyncio
async def test_collectors() -> None:
    """Test all platform collectors."""
    h1 = HackerOneCollector()
    h1_progs = await h1.collect()
    assert len(h1_progs) > 0
    assert h1_progs[0]["platform"] == "hackerone"

    bug = BugcrowdCollector()
    bug_progs = await bug.collect()
    assert len(bug_progs) > 0

    inti = IntigritiCollector()
    inti_progs = await inti.collect()
    assert len(inti_progs) > 0

    ywh = YesWeHackCollector()
    ywh_progs = await ywh.collect()
    assert len(ywh_progs) > 0


def test_scope_parser() -> None:
    """Test scope parsing into normalized assets."""
    raw = [
        "*.example.com",
        {"asset_type": "api", "value": "api.example.com", "in_scope": True},
        "Android Application",
        "exclude:admin.example.com"
    ]
    assets = ScopeParser.parse_scope_items(raw)
    assert len(assets) == 4
    assert assets[0]["value"] == "*.example.com"
    assert assets[1]["asset_type"] == "api"
    assert assets[2]["asset_type"] == "mobile_app"
    assert assets[3]["in_scope"] is False


def test_opportunity_scorer() -> None:
    """Test opportunity scoring algorithm."""
    program = {"reward_min": 1000, "reward_max": 25000, "status": "active", "created_date": "2026-01-01"}
    company = {"technologies": ["Python", "GraphQL", "Kubernetes"]}
    scopes = [{"asset_type": "api", "value": "api.test.com", "in_scope": True}, {"asset_type": "domain", "value": "*.test.com", "in_scope": True}]
    policy = {"tier": "A", "allowed_testing": "automation", "requires_human_review": True}

    res = OpportunityScorer.score_program(program, company, scopes, policy)
    assert res["score"] > 50
    assert res["program"] == program.get("name", None) or "Test"
    assert len(res["reason"]) > 0


def test_change_detector() -> None:
    """Test change detection between scope versions."""
    old_scopes = [{"asset_type": "domain", "value": "api.example.com", "in_scope": True}]
    new_scopes = [
        {"asset_type": "domain", "value": "api.example.com", "in_scope": True},
        {"asset_type": "domain", "value": "mobile.example.com", "in_scope": True}
    ]
    changes = ChangeDetector.detect_scope_changes(old_scopes, new_scopes)
    assert len(changes) == 1
    assert "mobile.example.com" in changes[0]
