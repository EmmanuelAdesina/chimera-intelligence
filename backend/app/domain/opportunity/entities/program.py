"""Program entity — a single bug bounty program."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class Program(BaseModel):
    """A bug bounty program collected from an external platform."""

    id: int | None = None
    name: str
    platform: str
    url: str
    status: str = "active"
    reward_min: float | None = None
    reward_max: float | None = None
    program_type: str | None = None
    rules: str | None = None
    automation_policy: dict[str, Any] = Field(default_factory=dict)
    company_id: int | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
