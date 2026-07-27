"""Promote evidence into the knowledge graph.

This is the convergence point: every domain's evidence can be promoted into
knowledge facts. Keeping the promotion logic here (application) — not in the
knowledge domain — means the knowledge graph stays a generic store that all
domains write into, which is what makes knowledge the heart.
"""

from app.domain.evidence.entities.evidence import Evidence
from app.domain.knowledge.contracts.services import KnowledgeGraph
from app.domain.knowledge.entities.knowledge import KnowledgeFact


async def promote_evidence_to_knowledge(
    evidence: Evidence, knowledge: KnowledgeGraph
) -> KnowledgeFact:
    """Promote a single piece of evidence into a confirmed knowledge fact."""
    fact = KnowledgeFact(
        subject_type=evidence.subject_type,
        subject_id=evidence.subject_id,
        predicate="observed",
        obj=evidence.claim,
        evidence_ids=[evidence.id] if evidence.id is not None else [],
        confidence=evidence.confidence,
        metadata={"source": evidence.source, "source_url": evidence.source_url},
    )
    return await knowledge.add_fact(fact)
