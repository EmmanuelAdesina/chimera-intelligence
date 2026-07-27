"""Default InsightEngine implementation.

Reads the knowledge graph and derives simple, explainable insights. Replace with
a richer reasoning engine (LLM, statistical, anomaly detection) by implementing
the same `InsightEngine` port — no other layer changes.
"""

from app.domain.insights.contracts.services import InsightEngine
from app.domain.insights.entities.insight import Insight
from app.domain.knowledge.contracts.services import KnowledgeGraph


class DefaultInsightEngine(InsightEngine):
    """Derives predicate-summary insights from a subject's confirmed facts."""

    def __init__(self, knowledge: KnowledgeGraph) -> None:
        self._knowledge = knowledge

    async def derive(self, subject_type: str, subject_id: int) -> list[Insight]:
        facts = await self._knowledge.facts_for_subject(subject_type, subject_id)
        if not facts:
            return []

        # Summarize the distinct predicates known about this subject.
        by_predicate: dict[str, list[str]] = {}
        for fact in facts:
            by_predicate.setdefault(fact.predicate, []).append(fact.obj)

        summary_parts = [f"{pred}={', '.join(objs)}" for pred, objs in by_predicate.items()]
        summary = f"{subject_type}#{subject_id}: " + "; ".join(summary_parts)

        return [
            Insight(
                kind="summary",
                summary=summary,
                scope={"subject_type": subject_type, "subject_id": subject_id},
                supporting_fact_ids=[f.id for f in facts if f.id is not None],
                confidence=min(1.0, 0.25 * len(facts)),
            )
        ]

    async def list_recent(self, limit: int = 20) -> list[Insight]:
        return [
            Insight(kind="summary", summary="Knowledge graph is accumulating facts."),
        ][:limit]
