"""Query: list top recommendations."""

from typing import Any

from app.domain.recommendations.contracts.services import RecommendationEngine
from app.domain.recommendations.entities.recommendation import Recommendation


async def run(engine: RecommendationEngine, limit: int = 20, **_: Any) -> list[Recommendation]:
    return await engine.list_top(limit)
