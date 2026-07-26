<<<<<<< HEAD
"""Historical intelligence manager."""

from datetime import datetime
from typing import Any, Dict, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.models.history import ProgramSnapshot
from backend.app.models.portfolio import ResearchHistoryEntry


class HistoryManager:
    """Manages historical intelligence memory and research audit logs."""

    @staticmethod
    async def record_snapshot(session: AsyncSession, program_id: int, data: Dict[str, Any], change_log: List[str]) -> ProgramSnapshot:
        """Record program snapshot."""
        snapshot = ProgramSnapshot(
            program_id=program_id,
            snapshot_date=datetime.utcnow(),
            data=data,
            change_log=change_log,
        )
        session.add(snapshot)
        await session.commit()
        await session.refresh(snapshot)
        return snapshot

    @staticmethod
    async def log_research_action(session: AsyncSession, program_id: int | None, action: str, details: Dict[str, Any]) -> ResearchHistoryEntry:
        """Log research history action."""
        entry = ResearchHistoryEntry(
            program_id=program_id,
            action=action,
            details=details,
            timestamp=datetime.utcnow(),
        )
        session.add(entry)
        await session.commit()
        await session.refresh(entry)
        return entry
=======
"""Historical change log queries and storage.

Not yet implemented — lands in Milestone 3 (Intelligence).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
