"""History repository adapter (immutable facts over time)."""

from sqlalchemy import select

from app.domain.history.contracts.repository import HistoryRepository
from app.domain.history.entities.history_entry import HistoryEntry
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import HistoryEntryORM


class SqlAlchemyHistoryRepository(HistoryRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_history(self, entry: HistoryEntry) -> HistoryEntry:
        async with self._sessions.session() as session:
            orm = HistoryEntryORM(
                program_id=entry.program_id,
                company_id=entry.company_id,
                action=entry.action,
                details=entry.details,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            entry.id = orm.id
            return entry

    async def list_history(self, program_id: int | None = None, limit: int = 20) -> list[HistoryEntry]:
        async with self._sessions.session() as session:
            query = select(HistoryEntryORM).order_by(HistoryEntryORM.created_at.desc()).limit(limit)
            if program_id:
                query = query.where(HistoryEntryORM.program_id == program_id)
            result = await session.execute(query)
            return [
                HistoryEntry(
                    id=orm.id,
                    program_id=orm.program_id,
                    company_id=orm.company_id,
                    action=orm.action,
                    details=orm.details or {},
                )
                for orm in result.scalars().all()
            ]
