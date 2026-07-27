"""Knowledge-domain service port — the graph all domains write into."""

from typing import Protocol, runtime_checkable

from app.domain.knowledge.entities.knowledge import KnowledgeFact
from app.domain.knowledge.entities.knowledge_edge import KnowledgeEdge


@runtime_checkable
class KnowledgeGraph(Protocol):
    """Promotes evidence into facts and queries the knowledge graph.

    This is the single converging point: company, opportunity, history, and
    evidence services all publish facts here. Insights and recommendations read
    from here.
    """

    async def add_fact(self, fact: KnowledgeFact) -> KnowledgeFact: ...
    async def add_edge(self, edge: KnowledgeEdge) -> KnowledgeEdge: ...
    async def facts_for_subject(self, subject_type: str, subject_id: int) -> list[KnowledgeFact]: ...
    async def neighbors(self, subject_type: str, subject_id: int, relation: str | None = None) -> list[KnowledgeEdge]: ...
