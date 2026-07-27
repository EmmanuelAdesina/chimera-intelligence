"""Knowledge API endpoints — read the heart of the platform."""

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_container
from app.application.queries import get_knowledge
from app.kernel.container import Container

router = APIRouter(prefix="/knowledge", tags=["knowledge"])


class KnowledgeResponse(BaseModel):
    facts: list[dict]
    neighbors: list[dict]


@router.get("/{subject_type}/{subject_id}", response_model=KnowledgeResponse)
async def read_knowledge(
    subject_type: str,
    subject_id: int,
    relation: str | None = None,
    container: Container = Depends(get_container),
) -> KnowledgeResponse:
    result = await get_knowledge(
        knowledge=container.knowledge,
        subject_type=subject_type,
        subject_id=subject_id,
        relation=relation,
    )
    return KnowledgeResponse(
        facts=[f.model_dump() for f in result["facts"]],
        neighbors=[n.model_dump() for n in result["neighbors"]],
    )
