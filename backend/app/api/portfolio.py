"""Portfolio Manager API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Optional
from pydantic import BaseModel

from backend.app.database.session import get_database_session_from_request
from backend.app.models.portfolio import PortfolioEntry, ResearchHistoryEntry
from backend.app.models.program import Program
from backend.app.memory.history import HistoryManager

router = APIRouter(prefix="/portfolio", tags=["portfolio"])


class PortfolioAddRequest(BaseModel):
    program_id: int
    status: str  # active_programs, watchlist, completed_programs
    priority: float = 0.0
    notes: Optional[str] = None


@router.get("/", summary="Get active portfolio, watchlist, and completed programs")
async def get_portfolio(
    portfolio_status: Optional[str] = None,
    session: AsyncSession = Depends(get_database_session_from_request),
) -> dict:
    """Retrieve portfolio breakdown: active_programs, watchlist, completed_programs, research_history."""
    query = select(PortfolioEntry, Program).join(Program, PortfolioEntry.program_id == Program.id)
    if portfolio_status:
        query = query.where(PortfolioEntry.status == portfolio_status)

    res = await session.execute(query)
    rows = res.all()

    active = []
    watchlist = []
    completed = []

    for entry, prog in rows:
        item = {
            "entry_id": entry.id,
            "program_id": prog.id,
            "name": prog.name,
            "platform": prog.platform,
            "priority": entry.priority,
            "notes": entry.notes,
            "reward_max": prog.reward_max,
            "added_at": entry.added_at.isoformat() if entry.added_at else None,
        }
        if entry.status == "active_programs":
            active.append(item)
        elif entry.status == "watchlist":
            watchlist.append(item)
        elif entry.status == "completed_programs":
            completed.append(item)

    # Sort by priority desc
    active.sort(key=lambda x: x["priority"], reverse=True)
    watchlist.sort(key=lambda x: x["priority"], reverse=True)
    completed.sort(key=lambda x: x["priority"], reverse=True)

    # Fetch research history
    hist_res = await session.execute(select(ResearchHistoryEntry).order_by(ResearchHistoryEntry.timestamp.desc()).limit(20))
    history_entries = hist_res.scalars().all()
    history = [{
        "id": h.id,
        "program_id": h.program_id,
        "action": h.action,
        "details": h.details,
        "timestamp": h.timestamp.isoformat() if h.timestamp else None,
    } for h in history_entries]

    return {
        "active_programs": active,
        "watchlist": watchlist,
        "completed_programs": completed,
        "research_history": history,
    }


@router.post("/", summary="Add program to portfolio or watchlist")
async def add_to_portfolio(
    body: PortfolioAddRequest,
    session: AsyncSession = Depends(get_database_session_from_request),
) -> dict:
    """Add a program to active portfolio, watchlist, or completed programs."""
    if body.status not in ("active_programs", "watchlist", "completed_programs"):
        raise HTTPException(status_code=400, detail="Invalid portfolio status category")

    stmt = select(Program).where(Program.id == body.program_id)
    res = await session.execute(stmt)
    prog = res.scalars().first()
    if not prog:
        raise HTTPException(status_code=404, detail="Program not found")

    entry = PortfolioEntry(
        program_id=body.program_id,
        status=body.status,
        priority=body.priority,
        notes=body.notes,
    )
    session.add(entry)
    await session.commit()
    await session.refresh(entry)

    await HistoryManager.log_research_action(
        session,
        program_id=body.program_id,
        action=f"Added to {body.status}",
        details={"name": prog.name, "priority": body.priority},
    )

    return {"status": "success", "portfolio_entry_id": entry.id}
