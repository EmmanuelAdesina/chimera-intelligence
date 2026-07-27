"""Query: list immutable history entries."""

from typing import Any

from app.domain.history.contracts.repository import HistoryRepository
from app.domain.history.entities.history_entry import HistoryEntry


async def run(
    repository: HistoryRepository, program_id: int | None = None, limit: int = 20, **_: Any
) -> list[HistoryEntry]:
    return await repository.list_history(program_id, limit)
