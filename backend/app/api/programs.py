"""Program API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from app.api.dependencies import get_container
from app.application.commands import collect_programs
from app.application.queries import get_program
from app.domain.opportunity.entities.program import Program
from app.kernel.container import Container
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)
router = APIRouter(prefix="/programs", tags=["programs"])


class ProgramListResponse(BaseModel):
    programs: list[Program]
    count: int


@router.get("/", response_model=ProgramListResponse)
async def list_programs(
    platform: str | None = None,
    status: str | None = None,
    limit: int = 100,
    offset: int = 0,
    container: Container = Depends(get_container),
) -> ProgramListResponse:
    programs = await container.program_repo.list_programs(platform, status, limit, offset)
    return ProgramListResponse(programs=programs, count=len(programs))


@router.post("/collect")
async def trigger_collection(container: Container = Depends(get_container)) -> dict:
    """Trigger a collection cycle (publishes program.collected events)."""
    result = await collect_programs(
        collectors=container.collectors,
        event_bus=container.event_bus,
    )
    return result


@router.get("/{program_id}")
async def get_program_endpoint(program_id: int, container: Container = Depends(get_container)) -> dict:
    result = await get_program(
        program_repo=container.program_repo,
        ranking_repo=container.ranking_repo,
        program_id=program_id,
    )
    if result["program"] is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program not found")
    return result
