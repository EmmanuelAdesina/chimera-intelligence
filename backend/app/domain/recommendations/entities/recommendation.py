"""Recommendation entity — actionable advice."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class Recommendation(BaseModel):
    """An actionable recommendation backed by insights."""

    id: int | None = None
    target_type: str  # program | company | portfolio
    target_id: int | None = None
    action: str
    rationale: str
    priority: str = "medium"  # low | medium | high | critical
    supporting_insight_ids: list[int] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
