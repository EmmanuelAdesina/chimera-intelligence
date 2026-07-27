"""HistoryEntry entity — an immutable, timestamped fact."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class HistoryEntry(BaseModel):
    """An append-only record of a discrete event in the platform's past.

    History entries are never mutated or deleted; corrections are new entries.
    """

    id: int | None = None
    program_id: int | None = None
    company_id: int | None = None
    action: str
    details: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
