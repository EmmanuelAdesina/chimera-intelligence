"""Command: record evidence and (optionally) promote it into knowledge."""

from typing import Any

from app.application.services.knowledge_promotion import promote_evidence_to_knowledge
from app.domain.evidence.contracts.services import EvidenceRecorder
from app.domain.evidence.entities.evidence import Evidence
from app.domain.knowledge.contracts.services import KnowledgeGraph
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


async def run(
    recorder: EvidenceRecorder,
    knowledge: KnowledgeGraph,
    evidence: Evidence,
    promote: bool = True,
    **_: Any,
) -> dict[str, Any]:
    saved = await recorder.record(evidence)
    fact_id = None
    if promote:
        fact = await promote_evidence_to_knowledge(saved, knowledge)
        fact_id = fact.id
    logger.info("command.record_evidence.complete", evidence_id=saved.id, fact_id=fact_id)
    return {"evidence_id": saved.id, "knowledge_fact_id": fact_id}
