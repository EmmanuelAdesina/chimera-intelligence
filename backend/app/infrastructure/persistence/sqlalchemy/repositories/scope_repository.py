"""Scope repository adapter."""

from sqlalchemy import func, select

from app.domain.opportunity.contracts.repository import ScopeRepository
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import ScopeORM


class SqlAlchemyScopeRepository(ScopeRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_scope(self, scope: ScopeAsset) -> ScopeAsset:
        async with self._sessions.session() as session:
            orm = ScopeORM(
                program_id=scope.program_id,
                asset_type=scope.asset_type,
                value=scope.value,
                in_scope=scope.in_scope,
                description=scope.description,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            scope.id = orm.id
            return scope

    async def list_scopes_for_program(self, program_id: int) -> list[ScopeAsset]:
        async with self._sessions.session() as session:
            result = await session.execute(select(ScopeORM).where(ScopeORM.program_id == program_id))
            return [self._to_entity(orm) for orm in result.scalars().all()]

    async def count_scopes(self) -> int:
        async with self._sessions.session() as session:
            result = await session.execute(select(func.count()).select_from(ScopeORM))
            return result.scalar_one()

    @staticmethod
    def _to_entity(orm: ScopeORM) -> ScopeAsset:
        return ScopeAsset(
            id=orm.id,
            program_id=orm.program_id,
            asset_type=orm.asset_type,
            value=orm.value,
            in_scope=orm.in_scope,
            description=orm.description,
        )
