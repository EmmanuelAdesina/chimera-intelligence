"""Tests for the knowledge pipeline: evidence -> knowledge -> insights."""

import pytest

from app.application.commands import record_evidence
from app.application.services import promote_evidence_to_knowledge
from app.domain.evidence.entities.evidence import Evidence


@pytest.mark.asyncio
async def test_record_evidence_promotes_to_knowledge(container) -> None:
    evidence = Evidence(
        subject_type="company", subject_id=1, claim="Uses GraphQL", source="hackerone"
    )
    result = await record_evidence(
        recorder=container.evidence_recorder, knowledge=container.knowledge, evidence=evidence
    )
    assert result["evidence_id"] is not None
    assert result["knowledge_fact_id"] is not None

    facts = await container.knowledge.facts_for_subject("company", 1)
    assert any(f.obj == "Uses GraphQL" for f in facts)


@pytest.mark.asyncio
async def test_insight_engine_reads_knowledge(container) -> None:
    await container.knowledge.add_fact(
        __import__(
            "app.domain.knowledge.entities.knowledge", fromlist=["KnowledgeFact"]
        ).KnowledgeFact(
            subject_type="company", subject_id=7, predicate="observed", obj="X", confidence=1.0
        )
    )
    insights = await container.insight_engine.derive("company", 7)
    assert len(insights) == 1
    assert "7" in insights[0].summary
