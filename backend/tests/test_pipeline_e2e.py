"""End-to-end pipeline test: collect -> rank -> notify, and evidence -> knowledge.

Stitches the layers together through the real container to prove the architecture
works as a system, not just per-unit.
"""

from typing import Any

import pytest

from app.application.commands import collect_programs, record_evidence
from app.contracts.notification import NotificationMessage
from app.domain.evidence.entities.evidence import Evidence
from app.domain.opportunity.contracts.events import (
    HighOpportunityDetectedEvent,
    RankingCalculatedEvent,
)
from app.domain.opportunity.value_objects.ranking_result import RankingResult


class _RecorderNotifier:
    """Notifier that records sends on a class-level list (registry builds fresh
    instances per send, so we capture at the class level)."""

    channel_name = "telegram"
    sent: list[NotificationMessage] = []

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def send(self, message: NotificationMessage) -> bool:
        _RecorderNotifier.sent.append(message)
        return True


@pytest.fixture(autouse=True)
def _reset_recorder():
    _RecorderNotifier.sent.clear()
    yield
    _RecorderNotifier.sent.clear()


@pytest.mark.asyncio
async def test_full_pipeline(container) -> None:
    # Route notifications to the recorder by overriding the "telegram" channel.
    container.notifiers.register("telegram", _RecorderNotifier)

    # Capture ranking events produced by the collect handler.
    rankings: list[float] = []

    async def on_ranking(event: RankingCalculatedEvent) -> None:
        rankings.append(event.ranking.score)

    container.event_bus.subscribe("ranking.calculated", on_ranking)

    # 1) Collection -> handler normalizes scope + ranks every program.
    result = await collect_programs(collectors=container.collectors, event_bus=container.event_bus)
    assert result["programs"] == 3
    assert len(rankings) == 3  # one ranking per collected program

    # 2) A high-opportunity event triggers the notification handler.
    await container.event_bus.publish(
        HighOpportunityDetectedEvent(program_id=1, score=85.0, reasons=["High rewards"])
    )
    assert len(_RecorderNotifier.sent) == 1
    assert "85" in _RecorderNotifier.sent[0].title

    # 3) Evidence -> Knowledge -> Insight, and Recommendation from a saved ranking.
    await record_evidence(
        recorder=container.evidence_recorder,
        knowledge=container.knowledge,
        evidence=Evidence(subject_type="company", subject_id=1, claim="Runs GraphQL", source="h1"),
    )
    insights = await container.insight_engine.derive("company", 1)
    assert insights and "Runs GraphQL" in insights[0].summary

    await container.ranking_repo.save_ranking(
        RankingResult(program_id=1, score=90.0, priority="critical", recommended_action="Investigate")
    )
    recs = await container.recommendation_engine.list_top()
    assert any(r.target_id == 1 and r.priority == "critical" for r in recs)
