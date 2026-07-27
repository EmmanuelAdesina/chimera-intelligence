"""Default History implementation — records immutable facts over time."""

from app.domain.history.contracts.repository import HistoryRepository
from app.domain.history.contracts.services import History
from app.domain.history.entities.history_entry import HistoryEntry
from app.domain.opportunity.contracts.events import ChangeDetectedEvent


class PersistenceBackedHistory(History):
    """Stores history entries via the HistoryRepository."""

    def __init__(self, repository: HistoryRepository) -> None:
        self._repository = repository

    async def record_change(self, event: ChangeDetectedEvent) -> None:
        entry = HistoryEntry(
            program_id=event.program_id,
            action=f"change.{event.change_type}",
            details={
                "old_value": event.old_value,
                "new_value": event.new_value,
                "description": event.description,
            },
        )
        await self._repository.save_history(entry)

    async def log_research(self, entry: HistoryEntry) -> None:
        await self._repository.save_history(entry)

    async def get_changes_for_program(self, program_id: int, limit: int = 20) -> list[ChangeDetectedEvent]:
        return []
