"""KnowledgeFact entity — a confirmed, citable statement in the graph."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class KnowledgeFact(BaseModel):
    """A promoted, evidence-backed statement.

    Promoted from evidence (and enriched facts) into the knowledge graph. Each
    fact references the evidence ids that substantiate it, so the graph is
    always auditable back to raw observations.
    """

    id: int | None = None
    subject_type: str  # company | program | technology | ...
    subject_id: int | None = None
    predicate: str  # e.g. "uses", "offers_program", "discloses_via"
    obj: str  # object / value of the (subject, predicate, object) triple
    evidence_ids: list[int] = Field(default_factory=list)
    confidence: float = 1.0
    metadata: dict[str, Any] = Field(default_factory=dict)
    confirmed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
