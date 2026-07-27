"""Program API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from app.api.dependencies import get_container
from app.application.commands.collect_programs import collect_programs
from app.application.queries.get_program import get_program as find_program
from app.kernel.container import Container
from app.domain.entities import Program
from app.infrastructure.logging.structlog_config import get_logger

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
    programs = await container.persistence.list_programs(platform, status, limit, offset)
    return ProgramListResponse(programs=programs, count=len(programs))


@router.post("/collect")
async def trigger_collection(container: Container = Depends(get_container)) -> dict:
    """Trigger the collection use case."""
    collected = await collect_programs(container)
    return {"status": "success", "collected": collected}


@router.get("/{program_id}")
async def get_program(program_id: int, container: Container = Depends(get_container)) -> Program:
    prog = await find_program(container, program_id)
    if not prog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program not found")
    return prog
