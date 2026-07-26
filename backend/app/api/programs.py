"""Program API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from app.api.dependencies import get_container
from app.platform.container import Container
from app.platform.contracts.models import Program
from app.platform.logging.structlog_config import get_logger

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
    """Trigger a collection cycle via event bus."""
    from app.platform.contracts.events import ProgramCollectedEvent

    for name in container.collectors.list_collectors():
        collector = container.collectors.build(name)
        programs = await collector.collect()
        for prog in programs:
            await container.event_bus.publish(ProgramCollectedEvent(program=prog))

    return {"status": "success", "message": "Collection cycle triggered"}


@router.get("/{program_id}")
async def get_program(program_id: int, container: Container = Depends(get_container)) -> Program:
    prog = await container.persistence.get_program(program_id)
    if not prog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program not found")
    return prog
