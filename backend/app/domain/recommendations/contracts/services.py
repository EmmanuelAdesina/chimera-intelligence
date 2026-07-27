"""Recommendations-domain service port."""

from typing import Protocol, runtime_checkable

from app.domain.recommendations.entities.recommendation import Recommendation


@runtime_checkable
class RecommendationEngine(Protocol):
    """Turns insights into actionable recommendations."""

    async def recommend_for(self, target_type: str, target_id: int) -> list[Recommendation]: ...
    async def list_top(self, limit: int = 20) -> list[Recommendation]: ...
