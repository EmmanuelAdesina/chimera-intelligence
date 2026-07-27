"""Capability repository adapter — persisted activation state for the capabilities domain."""

from sqlalchemy import select

from app.domain.capabilities.contracts.repository import CapabilityRepository
from app.domain.capabilities.entities.capability import Capability
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import CapabilityORM


class SqlAlchemyCapabilityRepository(CapabilityRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save(self, capability: Capability) -> Capability:
        async with self._sessions.session() as session:
            orm = await session.get(CapabilityORM, capability.key)
            if orm is None:
                orm = CapabilityORM(key=capability.key)
            orm.name = capability.name
            orm.active = capability.active
            orm.config = capability.config
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            return capability

    async def get(self, key: str) -> Capability | None:
        async with self._sessions.session() as session:
            orm = await session.get(CapabilityORM, key)
            return self._to_entity(orm) if orm else None

    async def list_all(self) -> list[Capability]:
        async with self._sessions.session() as session:
            result = await session.execute(select(CapabilityORM))
            return [self._to_entity(orm) for orm in result.scalars().all()]

    @staticmethod
    def _to_entity(orm: CapabilityORM) -> Capability:
        return Capability(key=orm.key, name=orm.name, active=orm.active, config=orm.config or {})
