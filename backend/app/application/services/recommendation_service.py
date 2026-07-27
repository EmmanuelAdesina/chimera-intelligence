"""Default RecommendationEngine implementation.

Reads computed rankings and turns high-opportunity programs into actionable
recommendations. Swap in a richer engine (LLM, optimization) by implementing the
same `RecommendationEngine` port — no other layer changes.
"""

from app.domain.opportunity.contracts.repository import RankingRepository
from app.domain.recommendations.contracts.services import RecommendationEngine
from app.domain.recommendations.entities.recommendation import Recommendation


class DefaultRecommendationEngine(RecommendationEngine):
    """Derives recommendations from opportunity rankings."""

    def __init__(self, ranking_repo: RankingRepository | None = None) -> None:
        self._rankings = ranking_repo

    async def recommend_for(self, target_type: str, target_id: int) -> list[Recommendation]:
        if target_type == "program" and self._rankings is not None:
            ranking = await self._rankings.get_ranking_for_program(target_id)
            if ranking is not None:
                return [self._from_ranking(target_id, ranking)]
        return [
            Recommendation(
                target_type=target_type,
                target_id=target_id,
                action="Monitor",
                rationale="No computed ranking yet; monitor for changes.",
                priority="medium",
            )
        ]

    async def list_top(self, limit: int = 20) -> list[Recommendation]:
        if self._rankings is None:
            return []
        rankings = await self._rankings.list_top_rankings(limit)
        return [self._from_ranking(r.program_id, r) for r in rankings]

    @staticmethod
    def _from_ranking(program_id: int, ranking) -> Recommendation:
        return Recommendation(
            target_type="program",
            target_id=program_id,
            action=ranking.recommended_action or "Investigate",
            rationale=f"Opportunity score {ranking.score}/100 ({ranking.priority}). "
                     + "; ".join(ranking.reasoning[:2]),
            priority=ranking.priority,
            metadata={"score": ranking.score},
        )
