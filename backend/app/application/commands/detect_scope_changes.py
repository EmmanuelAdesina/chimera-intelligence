"""Command: detect scope changes for a program and publish change events."""

from typing import Any

from app.contracts.bus import EventBus
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.services.change_detector import ChangeDetector
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


async def run(
    change_detector: ChangeDetector,
    event_bus: EventBus,
    program_id: int,
    old: list[ScopeAsset],
    new: list[ScopeAsset],
    **_: Any,
) -> dict[str, Any]:
    """Emit a change event for each added/removed scope asset."""
    events = change_detector.detect_scope_changes(program_id, old, new)
    for event in events:
        await event_bus.publish(event)
    logger.info("command.detect_scope_changes.complete", program_id=program_id, changes=len(events))
    return {"status": "success", "changes": len(events)}
