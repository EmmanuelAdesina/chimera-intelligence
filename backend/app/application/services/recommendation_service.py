"""Default RecommendationEngine implementation."""

from app.domain.recommendations.contracts.services import RecommendationEngine
from app.domain.recommendations.entities.recommendation import Recommendation


class DefaultRecommendationEngine(RecommendationEngine):
    """Turns ranking/insight signals into simple recommendations."""

    async def recommend_for(self, target_type: str, target_id: int) -> list[Recommendation]:
        return [
            Recommendation(
                target_type=target_type,
                target_id=target_id,
                action="Investigate",
                rationale="Default recommendation pending insight engine enrichment.",
                priority="medium",
            )
        ]

    async def list_top(self, limit: int = 20) -> list[Recommendation]:
        return []
