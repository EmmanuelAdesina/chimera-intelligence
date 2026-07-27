"""Default history implementation backed by persistence."""

from app.domain.events import ChangeDetectedEvent
from app.domain.entities import ResearchHistoryEntry
from app.infrastructure.logging.structlog_config import get_logger
from app.infrastructure.persistence.interface import Persistence
from app.history.interface import History

logger = get_logger(__name__)


class PersistenceBackedHistory:
    """Stores history via the persistence abstraction."""

    def __init__(self, persistence: Persistence) -> None:
        self._persistence = persistence

    async def record_change(self, event: ChangeDetectedEvent) -> None:
        """Append a change fact; history is never updated in place."""
        await self._persistence.save_research_history(
            ResearchHistoryEntry(
                program_id=event.program_id,
                action=f"change.{event.change_type}",
                details={
                    "event_id": event.event_id,
                    "trace_id": event.trace_id,
                    "old_value": event.old_value,
                    "new_value": event.new_value,
                    "description": event.description,
                },
                timestamp=event.timestamp,
            )
        )
        logger.info("history.change_recorded", program_id=event.program_id, change_type=event.change_type)

    async def log_research(self, entry: ResearchHistoryEntry) -> None:
        await self._persistence.save_research_history(entry)
        logger.info("history.research_logged", program_id=entry.program_id, action=entry.action)

    async def get_changes_for_program(self, program_id: int, limit: int = 20) -> list[ChangeDetectedEvent]:
        return []
