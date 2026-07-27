"""Tests for the substantive recommendation + insight engines."""

import pytest

from app.application.services import DefaultInsightEngine, DefaultRecommendationEngine
from app.domain.opportunity.value_objects.ranking_result import RankingResult


@pytest.mark.asyncio
async def test_recommendation_engine_reads_rankings(container) -> None:
    await container.ranking_repo.save_ranking(
        RankingResult(
            program_id=42,
            score=88.0,
            priority="critical",
            reasoning=["High rewards ($20k+ max payout)", "Very new program (< 30 days)"],
            recommended_action="Investigate high-value targets",
        )
    )
    engine = DefaultRecommendationEngine(container.ranking_repo)

    recs = await engine.recommend_for("program", 42)
    assert recs and recs[0].priority == "critical"
    assert "88" in recs[0].rationale

    top = await engine.list_top()
    assert any(r.target_id == 42 for r in top)


@pytest.mark.asyncio
async def test_insight_engine_summarizes_predicates(container) -> None:
    engine = DefaultInsightEngine(container.knowledge)
    await container.knowledge.add_fact(
        __import__(
            "app.domain.knowledge.entities.knowledge", fromlist=["KnowledgeFact"]
        ).KnowledgeFact(
            subject_type="company", subject_id=3, predicate="uses", obj="GraphQL", confidence=1.0
        )
    )
    insights = await engine.derive("company", 3)
    assert insights
    assert "uses=GraphQL" in insights[0].summary
