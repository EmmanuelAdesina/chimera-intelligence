"""Capabilities API endpoints — manage persisted activation state.

Writes go through the capabilities domain (which publishes a snapshot); reads
hit the kernel's in-memory O(1) cache.
"""

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_container
from app.kernel.container import Container

router = APIRouter(prefix="/capabilities", tags=["capabilities"])


class CapabilityState(BaseModel):
    key: str
    active: bool


class CapabilityResponse(BaseModel):
    capabilities: dict[str, bool]
    version: str


@router.get("/", response_model=CapabilityResponse)
async def list_capabilities(container: Container = Depends(get_container)) -> CapabilityResponse:
    """Read from the kernel's in-memory cache (O(1), no DB call)."""
    snapshot = container.capabilities.snapshot()
    return CapabilityResponse(capabilities=dict(snapshot.capabilities), version=snapshot.version)


@router.put("/{key}", response_model=CapabilityState)
async def set_capability(
    key: str,
    state: CapabilityState,
    container: Container = Depends(get_container),
) -> CapabilityState:
    """Persist activation state via the capabilities domain (publishes a snapshot)."""
    await container.capability_store.set_active(state.key, state.active)
    return state
