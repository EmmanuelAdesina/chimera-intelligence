"""Default InsightEngine implementation.

Reads the knowledge graph and derives simple insights. Replace with a richer
reasoning engine (LLM, statistical) by implementing the same `InsightEngine`
port — no other layer changes.
"""

from datetime import datetime, timezone

from app.domain.insights.contracts.services import InsightEngine
from app.domain.insights.entities.insight import Insight
from app.domain.knowledge.contracts.services import KnowledgeGraph


class DefaultInsightEngine(InsightEngine):
    """Derives trivial insights from fact counts per subject."""

    def __init__(self, knowledge: KnowledgeGraph) -> None:
        self._knowledge = knowledge

    async def derive(self, subject_type: str, subject_id: int) -> list[Insight]:
        facts = await self._knowledge.facts_for_subject(subject_type, subject_id)
        if not facts:
            return []
        return [
            Insight(
                kind="summary",
                summary=f"{subject_type}#{subject_id} has {len(facts)} confirmed facts",
                scope={"subject_type": subject_type, "subject_id": subject_id},
                supporting_fact_ids=[f.id for f in facts if f.id is not None],
                confidence=min(1.0, 0.2 * len(facts)),
            )
        ]

    async def list_recent(self, limit: int = 20) -> list[Insight]:
        return [
            Insight(
                kind="summary",
                summary="Knowledge graph is growing",
                created_at=datetime.now(timezone.utc),
            )
        ][:limit]
