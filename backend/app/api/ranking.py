"""Opportunity Ranking API endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from backend.app.database.session import get_database_session_from_request
from backend.app.models.program import Program
from backend.app.models.ranking import Ranking

router = APIRouter(prefix="/ranking", tags=["ranking"])


@router.get("/recommendations", summary="Get highest-value research targets today")
async def get_recommendations(
    limit: int = 10,
    session: AsyncSession = Depends(get_database_session_from_request),
) -> List[dict]:
    """Return top recommended bounty programs ordered by Opportunity Score for researcher leverage."""
    stmt = select(Ranking, Program).join(Program, Ranking.program_id == Program.id).order_by(Ranking.score.desc()).limit(limit)
    res = await session.execute(stmt)
    rows = res.all()

    recommendations = []
    for ranking, program in rows:
        recommendations.append({
            "program_id": program.id,
            "program": program.name,
            "platform": program.platform,
            "url": program.url,
            "score": ranking.score,
            "reasons": ranking.reasons,
            "factors": ranking.factors,
            "reward_max": program.reward_max,
        })
    return recommendations
