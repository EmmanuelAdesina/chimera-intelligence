"""Query: read knowledge facts (and neighbors) for a subject."""

from typing import Any

from app.domain.knowledge.contracts.services import KnowledgeGraph


async def run(
    knowledge: KnowledgeGraph,
    subject_type: str,
    subject_id: int,
    relation: str | None = None,
    **_: Any,
) -> dict[str, Any]:
    facts = await knowledge.facts_for_subject(subject_type, subject_id)
    neighbors = await knowledge.neighbors(subject_type, subject_id, relation)
    return {"facts": facts, "neighbors": neighbors}
