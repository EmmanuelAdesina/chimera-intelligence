"""KnowledgeEdge entity — a typed relationship between two facts/subjects."""

from typing import Any

from pydantic import BaseModel, Field


class KnowledgeEdge(BaseModel):
    """A directed, typed edge in the knowledge graph.

    Designed to live natively in a graph store (Neo4j) while remaining a plain
    serializable record for other adapters.
    """

    id: int | None = None
    from_subject_type: str
    from_subject_id: int
    to_subject_type: str
    to_subject_id: int
    relation: str
    weight: float = 1.0
    evidence_ids: list[int] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
