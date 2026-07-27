"""Portfolio entry entity."""
from datetime import datetime, timezone
from pydantic import BaseModel, Field
class PortfolioEntry(BaseModel):
    id: int | None = None
    program_id: int
    status: str
    priority: float = 0.0
    notes: str | None = None
    added_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
