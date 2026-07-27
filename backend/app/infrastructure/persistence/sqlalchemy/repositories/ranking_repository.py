"""Ranking repository adapter."""

from sqlalchemy import select

from app.domain.opportunity.contracts.repository import RankingRepository
from app.domain.opportunity.value_objects.ranking_result import RankingResult
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import RankingORM


class SqlAlchemyRankingRepository(RankingRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_ranking(self, ranking: RankingResult) -> RankingResult:
        async with self._sessions.session() as session:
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
        async with self._sessions.session() as session:
            result = await session.execute(select(RankingORM).where(RankingORM.program_id == program_id))
            orm = result.scalar_one_or_none()
            return self._to_entity(orm) if orm else None

    async def list_top_rankings(self, limit: int = 10) -> list[RankingResult]:
        async with self._sessions.session() as session:
            result = await session.execute(select(RankingORM).order_by(RankingORM.score.desc()).limit(limit))
            return [self._to_entity(orm) for orm in result.scalars().all()]

    @staticmethod
    def _to_entity(orm: RankingORM) -> RankingResult:
        return RankingResult(
            program_id=orm.program_id,
            score=orm.score,
            priority=orm.priority or "low",
            reasoning=orm.reasoning or [],
            recommended_action=orm.recommended_action,
            factors=orm.factors or {},
        )
