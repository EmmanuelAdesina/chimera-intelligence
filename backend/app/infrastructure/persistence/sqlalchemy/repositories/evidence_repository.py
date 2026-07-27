"""Evidence repository adapter."""

from sqlalchemy import select

from app.domain.evidence.contracts.repository import EvidenceRepository
from app.domain.evidence.entities.evidence import Evidence
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import EvidenceORM


class SqlAlchemyEvidenceRepository(EvidenceRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_evidence(self, evidence: Evidence) -> Evidence:
        async with self._sessions.session() as session:
            orm = EvidenceORM(
                subject_type=evidence.subject_type,
                subject_id=evidence.subject_id,
                claim=evidence.claim,
                source=evidence.source,
                source_url=evidence.source_url,
                confidence=evidence.confidence,
                raw=evidence.raw,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            evidence.id = orm.id
            return evidence

    async def list_for_subject(self, subject_type: str, subject_id: int, limit: int = 50) -> list[Evidence]:
        async with self._sessions.session() as session:
            result = await session.execute(
                select(EvidenceORM)
                .where(EvidenceORM.subject_type == subject_type, EvidenceORM.subject_id == subject_id)
                .order_by(EvidenceORM.created_at.desc())
                .limit(limit)
            )
            return [self._to_entity(orm) for orm in result.scalars().all()]

    @staticmethod
    def _to_entity(orm: EvidenceORM) -> Evidence:
        return Evidence(
            id=orm.id,
            subject_type=orm.subject_type,
            subject_id=orm.subject_id,
            claim=orm.claim,
            source=orm.source,
            source_url=orm.source_url,
            confidence=orm.confidence,
            raw=orm.raw or {},
        )
