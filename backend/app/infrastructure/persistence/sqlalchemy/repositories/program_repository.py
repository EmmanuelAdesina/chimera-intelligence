"""Program repository adapter."""

from sqlalchemy import func, select

from app.domain.opportunity.contracts.repository import ProgramRepository
from app.domain.opportunity.entities.program import Program
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import ProgramORM


class SqlAlchemyProgramRepository(ProgramRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_program(self, program: Program) -> Program:
        async with self._sessions.session() as session:
            orm = ProgramORM(
                name=program.name,
                platform=program.platform,
                url=program.url,
                status=program.status,
                reward_min=program.reward_min,
                reward_max=program.reward_max,
                program_type=program.program_type,
                rules=program.rules,
                automation_policy=program.automation_policy,
                company_id=program.company_id,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            program.id = orm.id
            return program

    async def get_program(self, program_id: int) -> Program | None:
        async with self._sessions.session() as session:
            orm = await session.get(ProgramORM, program_id)
            return self._to_entity(orm) if orm else None

    async def get_program_by_name_platform(self, name: str, platform: str) -> Program | None:
        async with self._sessions.session() as session:
            result = await session.execute(
                select(ProgramORM).where(ProgramORM.name == name, ProgramORM.platform == platform)
            )
            orm = result.scalar_one_or_none()
            return self._to_entity(orm) if orm else None

    async def list_programs(
        self, platform: str | None = None, status: str | None = None, limit: int = 100, offset: int = 0
    ) -> list[Program]:
        async with self._sessions.session() as session:
            query = select(ProgramORM)
            if platform:
                query = query.where(ProgramORM.platform == platform)
            if status:
                query = query.where(ProgramORM.status == status)
            query = query.limit(limit).offset(offset)
            result = await session.execute(query)
            return [self._to_entity(orm) for orm in result.scalars().all()]

    async def count_programs(self) -> int:
        async with self._sessions.session() as session:
            result = await session.execute(select(func.count()).select_from(ProgramORM))
            return result.scalar_one()

    @staticmethod
    def _to_entity(orm: ProgramORM) -> Program:
        return Program(
            id=orm.id,
            name=orm.name,
            platform=orm.platform,
            url=orm.url,
            status=orm.status,
            reward_min=orm.reward_min,
            reward_max=orm.reward_max,
            program_type=orm.program_type,
            rules=orm.rules,
            automation_policy=orm.automation_policy,
            company_id=orm.company_id,
        )
