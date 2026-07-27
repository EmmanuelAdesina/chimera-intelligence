"""RankingResult value object — the scored outcome of ranking a program."""

from typing import Any

from pydantic import BaseModel, Field


class RankingResult(BaseModel):
    """Opportunity ranking result with explainable factors."""

    program_id: int
    score: float
    priority: str  # low | medium | high | critical
    reasoning: list[str] = Field(default_factory=list)
    recommended_action: str | None = None
    factors: dict[str, float] = Field(default_factory=dict)

    @property
    def is_high(self) -> bool:
        return self.score >= 70.0
