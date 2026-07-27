"""Insight entity — a derived conclusion from the knowledge graph."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class Insight(BaseModel):
    """A higher-order, derived statement produced by a reasoning engine."""

    id: int | None = None
    kind: str  # trend | correlation | anomaly | prediction
    summary: str
    scope: dict[str, Any] = Field(default_factory=dict)
    supporting_fact_ids: list[int] = Field(default_factory=list)
    confidence: float = 0.0
    engine: str = "default"  # which reasoning engine produced it
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
