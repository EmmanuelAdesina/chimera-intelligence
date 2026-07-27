"""Immutable historical research fact."""
from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, Field
class ResearchHistoryEntry(BaseModel):
    id: int | None = None
    program_id: int | None = None
    action: str
    details: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
