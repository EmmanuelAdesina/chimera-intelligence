"""Memory interface."""

from typing import Protocol

from app.platform.contracts.events import ChangeDetectedEvent
from app.platform.contracts.models import ResearchHistoryEntry


class Memory(Protocol):
    """Records and retrieves historical intelligence."""

    async def record_change(self, event: ChangeDetectedEvent) -> None: ...
    async def log_research(self, entry: ResearchHistoryEntry) -> None: ...
    async def get_changes_for_program(self, program_id: int, limit: int = 20) -> list[ChangeDetectedEvent]: ...
