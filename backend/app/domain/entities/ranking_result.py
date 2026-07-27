"""Computed opportunity ranking value."""
from pydantic import BaseModel, Field
class RankingResult(BaseModel):
    program_id: int
    score: float
    priority: str
    reasoning: list[str] = Field(default_factory=list)
    recommended_action: str | None = None
    factors: dict[str, float] = Field(default_factory=dict)
