"""SQLAlchemy persistence implementation.

Principle 2: Replaceable via config.
Principle 12: Exposes only contract models, never ORM internals.
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.config.interface import Config
from app.domain.entities import (
    Company,
    PortfolioEntry,
    Program,
    RankingResult,
    ResearchHistoryEntry,
    ScopeAsset,
)
from app.infrastructure.logging.structlog_config import get_logger
from app.infrastructure.persistence.interface import Persistence
from app.infrastructure.persistence.sqlalchemy.engine import build_engine, build_session_factory
from app.infrastructure.persistence.sqlalchemy.models import (
    CompanyORM,
    PortfolioEntryORM,
    ProgramORM,
    RankingORM,
    ResearchHistoryORM,
    ScopeORM,
)

logger = get_logger(__name__)


class SQLAlchemyPersistence:
    """Production persistence using PostgreSQL + asyncpg."""

    def __init__(self, config: Config) -> None:
        self._engine = build_engine(config)
        self._session_factory = build_session_factory(self._engine)
        logger.info("persistence.sqlalchemy.initialized")

    async def close(self) -> None:
        await self._engine.dispose()
        logger.info("persistence.sqlalchemy.closed")

    async def save_program(self, program: Program) -> Program:
        async with self._session_factory() as session:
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
            logger.info("persistence.program.saved", program_id=orm.id, name=orm.name)
            return program

    async def get_program(self, program_id: int) -> Program | None:
        async with self._session_factory() as session:
            orm = await session.get(ProgramORM, program_id)
            return self._to_program(orm) if orm else None

    async def get_program_by_name_platform(self, name: str, platform: str) -> Program | None:
        async with self._session_factory() as session:
            result = await session.execute(
                select(ProgramORM).where(ProgramORM.name == name, ProgramORM.platform == platform)
            )
            orm = result.scalar_one_or_none()
            return self._to_program(orm) if orm else None

    async def list_programs(self, platform: str | None = None, status: str | None = None, limit: int = 100, offset: int = 0) -> list[Program]:
        async with self._session_factory() as session:
            query = select(ProgramORM)
            if platform:
                query = query.where(ProgramORM.platform == platform)
            if status:
                query = query.where(ProgramORM.status == status)
            query = query.limit(limit).offset(offset)
            result = await session.execute(query)
            return [self._to_program(orm) for orm in result.scalars().all()]

    async def count_programs(self) -> int:
        from sqlalchemy import func
        async with self._session_factory() as session:
            result = await session.execute(select(func.count()).select_from(ProgramORM))
            return result.scalar_one()

    async def save_scope(self, scope: ScopeAsset) -> ScopeAsset:
        async with self._session_factory() as session:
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
        async with self._session_factory() as session:
            result = await session.execute(
                select(ScopeORM).where(ScopeORM.program_id == program_id)
            )
            return [self._to_scope(orm) for orm in result.scalars().all()]

    async def count_scopes(self) -> int:
        from sqlalchemy import func
        async with self._session_factory() as session:
            result = await session.execute(select(func.count()).select_from(ScopeORM))
            return result.scalar_one()

    async def save_company(self, company: Company) -> Company:
        async with self._session_factory() as session:
            orm = CompanyORM(
                name=company.name,
                industry=company.industry,
                products=company.products,
                technologies=company.technologies,
                security_contact=company.security_contact,
                security_page=company.security_page,
                disclosure_policy=company.disclosure_policy,
                report_preferences=company.report_preferences,
                known_stack=company.known_stack,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            company.id = orm.id
            return company

    async def get_company(self, company_id: int) -> Company | None:
        async with self._session_factory() as session:
            orm = await session.get(CompanyORM, company_id)
            return self._to_company(orm) if orm else None

    async def save_ranking(self, ranking: RankingResult) -> RankingResult:
        async with self._session_factory() as session:
            orm = RankingORM(
                program_id=ranking.program_id,
                score=ranking.score,
                priority=ranking.priority,
                reasoning=ranking.reasoning,
                recommended_action=ranking.recommended_action,
                factors=ranking.factors,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            return ranking

    async def get_ranking_for_program(self, program_id: int) -> RankingResult | None:
        async with self._session_factory() as session:
            result = await session.execute(
                select(RankingORM).where(RankingORM.program_id == program_id)
            )
            orm = result.scalar_one_or_none()
            return self._to_ranking(orm) if orm else None

    async def list_top_rankings(self, limit: int = 10) -> list[RankingResult]:
        async with self._session_factory() as session:
            result = await session.execute(
                select(RankingORM).order_by(RankingORM.score.desc()).limit(limit)
            )
            return [self._to_ranking(orm) for orm in result.scalars().all()]

    async def save_portfolio_entry(self, entry: PortfolioEntry) -> PortfolioEntry:
        async with self._session_factory() as session:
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
        async with self._session_factory() as session:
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

    async def save_research_history(self, entry: ResearchHistoryEntry) -> ResearchHistoryEntry:
        async with self._session_factory() as session:
            orm = ResearchHistoryORM(
                program_id=entry.program_id,
                action=entry.action,
                details=entry.details,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            entry.id = orm.id
            return entry

    async def list_research_history(self, program_id: int | None = None, limit: int = 20) -> list[ResearchHistoryEntry]:
        async with self._session_factory() as session:
            query = select(ResearchHistoryORM).order_by(ResearchHistoryORM.created_at.desc()).limit(limit)
            if program_id:
                query = query.where(ResearchHistoryORM.program_id == program_id)
            result = await session.execute(query)
            return [
                ResearchHistoryEntry(
                    id=orm.id,
                    program_id=orm.program_id,
                    action=orm.action,
                    details=orm.details,
                )
                for orm in result.scalars().all()
            ]

    # --- Mappers ---
    def _to_program(self, orm: ProgramORM) -> Program:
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

    def _to_scope(self, orm: ScopeORM) -> ScopeAsset:
        return ScopeAsset(
            id=orm.id,
            program_id=orm.program_id,
            asset_type=orm.asset_type,
            value=orm.value,
            in_scope=orm.in_scope,
            description=orm.description,
        )

    def _to_company(self, orm: CompanyORM) -> Company:
        return Company(
            id=orm.id,
            name=orm.name,
            industry=orm.industry,
            products=orm.products or [],
            technologies=orm.technologies or [],
            security_contact=orm.security_contact,
            security_page=orm.security_page,
            disclosure_policy=orm.disclosure_policy,
            report_preferences=orm.report_preferences or {},
            known_stack=orm.known_stack or [],
        )

    def _to_ranking(self, orm: RankingORM) -> RankingResult:
        return RankingResult(
            program_id=orm.program_id,
            score=orm.score,
            priority=orm.priority or "low",
            reasoning=orm.reasoning or [],
            recommended_action=orm.recommended_action,
            factors=orm.factors or {},
        )
