"""History-domain service port."""

from typing import Protocol, runtime_checkable

from app.domain.history.entities.history_entry import HistoryEntry
from app.domain.opportunity.contracts.events import ChangeDetectedEvent


@runtime_checkable
class History(Protocol):
    """Records and retrieves immutable historical facts."""

    async def record_change(self, event: ChangeDetectedEvent) -> None: ...
    async def log_research(self, entry: HistoryEntry) -> None: ...
    async def get_changes_for_program(self, program_id: int, limit: int = 20) -> list[ChangeDetectedEvent]: ...
