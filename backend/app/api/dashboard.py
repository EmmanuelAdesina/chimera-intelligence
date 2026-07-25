"""Dashboard API endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.database.session import get_database_session_from_request
from backend.app.models.program import Program
from backend.app.models.scope import Scope
from backend.app.models.ranking import Ranking
from backend.app.models.portfolio import PortfolioEntry

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary", summary="Get Chimera V1 intelligence summary metrics")
async def get_dashboard_summary(
    session: AsyncSession = Depends(get_database_session_from_request),
) -> dict:
    """Retrieve V1 success metrics: total programs monitored, active scopes, top opportunity targets."""
    programs_res = await session.execute(select(Program))
    programs = programs_res.scalars().all()

    scopes_res = await session.execute(select(Scope))
    scopes = scopes_res.scalars().all()

    portfolio_res = await session.execute(select(PortfolioEntry))
    portfolio_entries = portfolio_res.scalars().all()

    top_ranking_res = await session.execute(select(Ranking, Program).join(Program, Ranking.program_id == Program.id).order_by(Ranking.score.desc()).limit(5))
    top_rows = top_ranking_res.all()

    top_targets = [{
        "program": prog.name,
        "platform": prog.platform,
        "score": rank.score,
        "reasons": rank.reasons,
    } for rank, prog in top_rows]

    platforms = {}
    for p in programs:
        platforms[p.platform] = platforms.get(p.platform, 0) + 1

    return {
        "total_programs": len(programs),
        "total_scopes": len(scopes),
        "active_portfolio_count": sum(1 for e in portfolio_entries if e.status == "active_programs"),
        "watchlist_count": sum(1 for e in portfolio_entries if e.status == "watchlist"),
        "platforms_monitored": platforms,
        "top_targets_today": top_targets,
        "message": "Chimera V1 Opportunity Intelligence Engine operational.",
    }
