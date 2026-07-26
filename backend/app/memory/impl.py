"""Default memory implementation backed by persistence."""

from app.platform.contracts.events import ChangeDetectedEvent
from app.platform.contracts.models import ResearchHistoryEntry
from app.platform.logging.structlog_config import get_logger
from app.platform.persistence.interface import Persistence
from app.memory.interface import Memory

logger = get_logger(__name__)


class PersistenceBackedMemory:
    """Stores history via the persistence abstraction."""

    def __init__(self, persistence: Persistence) -> None:
        self._persistence = persistence

    async def record_change(self, event: ChangeDetectedEvent) -> None:
        logger.info("memory.change_recorded", program_id=event.program_id, change_type=event.change_type)

    async def log_research(self, entry: ResearchHistoryEntry) -> None:
        await self._persistence.save_research_history(entry)
        logger.info("memory.research_logged", program_id=entry.program_id, action=entry.action)

    async def get_changes_for_program(self, program_id: int, limit: int = 20) -> list[ChangeDetectedEvent]:
        return []
