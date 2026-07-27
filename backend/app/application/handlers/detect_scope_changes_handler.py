"""Handler: change.detected -> record an immutable history entry."""

from typing import Any

from app.contracts.bus import Handler
from app.contracts.events import Event
from app.domain.history.contracts.services import History
from app.domain.opportunity.contracts.events import ChangeDetectedEvent
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


def make_handler(container: Any) -> Handler:
    history: History = container.history

    async def handler(event: Event) -> None:
        if not isinstance(event, ChangeDetectedEvent):
            return
        await history.record_change(event)
        logger.info("handler.change_detected", program_id=event.program_id, change_type=event.change_type)

    return handler
