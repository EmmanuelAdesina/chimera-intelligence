"""Command: promote existing evidence into the knowledge graph."""

from typing import Any

from app.application.services.knowledge_promotion import promote_evidence_to_knowledge
from app.domain.evidence.contracts.services import EvidenceRecorder
from app.domain.evidence.entities.evidence import Evidence
from app.domain.knowledge.contracts.services import KnowledgeGraph
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


async def run(
    evidence: Evidence,
    knowledge: KnowledgeGraph,
    recorder: EvidenceRecorder | None = None,
    **_: Any,
) -> dict[str, Any]:
    if evidence.id is None and recorder is not None:
        evidence = await recorder.record(evidence)
    fact = await promote_evidence_to_knowledge(evidence, knowledge)
    logger.info("command.publish_knowledge.complete", fact_id=fact.id)
    return {"knowledge_fact_id": fact.id}
