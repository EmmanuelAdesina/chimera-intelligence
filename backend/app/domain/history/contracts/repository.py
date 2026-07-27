"""History persistence ports."""

from typing import Protocol, runtime_checkable

from app.domain.history.entities.history_entry import HistoryEntry


@runtime_checkable
class HistoryRepository(Protocol):
    async def save_history(self, entry: HistoryEntry) -> HistoryEntry: ...
    async def list_history(self, program_id: int | None = None, limit: int = 20) -> list[HistoryEntry]: ...
