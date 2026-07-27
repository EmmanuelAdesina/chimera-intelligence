"""Evidence entity — a citable observation."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class Evidence(BaseModel):
    """A single piece of citable evidence backing a knowledge claim.

    Immutable once recorded. Provenance (source + raw) is mandatory so that
    knowledge can always be traced back to its origin.
    """

    id: int | None = None
    subject_type: str  # company | program | scope_asset | insight
    subject_id: int | None = None
    claim: str
    source: str  # collector name, enrichment provider, human, etc.
    source_url: str | None = None
    confidence: float = 1.0
    raw: dict[str, Any] = Field(default_factory=dict)
    collected_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
