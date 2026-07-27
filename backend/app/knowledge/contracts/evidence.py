"""Evidence contract published to the knowledge pipeline."""
from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, Field
class Evidence(BaseModel):
    source: str
    subject_id: str
    facts: dict[str, Any] = Field(default_factory=dict)
    observed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
