"""Portfolio API endpoints."""

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_container
from app.domain.portfolio.entities.portfolio_entry import PortfolioEntry
from app.kernel.container import Container

router = APIRouter(prefix="/portfolio", tags=["portfolio"])


class PortfolioResponse(BaseModel):
    entries: list[PortfolioEntry]


class PortfolioAddRequest(BaseModel):
    program_id: int
    status: str
    priority: float = 0.0
    notes: str | None = None


@router.get("/", response_model=PortfolioResponse)
async def list_portfolio(
    status: str | None = None,
    container: Container = Depends(get_container),
) -> PortfolioResponse:
    entries = await container.portfolio.list_by_status(status)
    return PortfolioResponse(entries=entries)


@router.post("/", response_model=PortfolioEntry)
async def add_to_portfolio(
    body: PortfolioAddRequest,
    container: Container = Depends(get_container),
) -> PortfolioEntry:
    entry = PortfolioEntry(
        program_id=body.program_id,
        status=body.status,
        priority=body.priority,
        notes=body.notes,
    )
    return await container.portfolio.add(entry)
