"""Portfolio repository adapter."""

from sqlalchemy import select

from app.domain.portfolio.contracts.repository import PortfolioRepository
from app.domain.portfolio.entities.portfolio_entry import PortfolioEntry
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import PortfolioEntryORM


class SqlAlchemyPortfolioRepository(PortfolioRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_portfolio_entry(self, entry: PortfolioEntry) -> PortfolioEntry:
        async with self._sessions.session() as session:
            orm = PortfolioEntryORM(
                program_id=entry.program_id,
                status=entry.status,
                priority=entry.priority,
                notes=entry.notes,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            entry.id = orm.id
            return entry

    async def list_portfolio(self, status: str | None = None) -> list[PortfolioEntry]:
        async with self._sessions.session() as session:
            query = select(PortfolioEntryORM)
            if status:
                query = query.where(PortfolioEntryORM.status == status)
            result = await session.execute(query)
            return [
                PortfolioEntry(
                    id=orm.id,
                    program_id=orm.program_id,
                    status=orm.status,
                    priority=orm.priority,
                    notes=orm.notes,
                )
                for orm in result.scalars().all()
            ]
