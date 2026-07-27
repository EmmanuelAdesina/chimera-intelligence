"""PortfolioEntry entity — a program the operator is tracking or working."""

from datetime import datetime, timezone

from pydantic import BaseModel, Field


class PortfolioEntry(BaseModel):
    """A program in the operator's portfolio."""

    id: int | None = None
    program_id: int
    status: str  # active_programs | watchlist | completed_programs
    priority: float = 0.0
    notes: str | None = None
    added_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
