"""Knowledge repository adapter (facts + edges).

The relational adapter persists the knowledge graph in tables. A graph store
(Neo4j) adapter can implement the same `KnowledgeGraph` port for traversal-heavy
workloads — swapping is a config change only.
"""

from sqlalchemy import select

from app.domain.knowledge.contracts.services import KnowledgeGraph
from app.domain.knowledge.entities.knowledge import KnowledgeFact
from app.domain.knowledge.entities.knowledge_edge import KnowledgeEdge
from app.infrastructure.logging import get_logger
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import (
    KnowledgeEdgeORM,
    KnowledgeFactORM,
)

logger = get_logger(__name__)


class SqlAlchemyKnowledgeRepository(KnowledgeGraph):
    """Relational implementation of the knowledge graph port."""

    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def add_fact(self, fact: KnowledgeFact) -> KnowledgeFact:
        async with self._sessions.session() as session:
            orm = KnowledgeFactORM(
                subject_type=fact.subject_type,
                subject_id=fact.subject_id,
                predicate=fact.predicate,
                obj=fact.obj,
                evidence_ids=fact.evidence_ids,
                confidence=fact.confidence,
                metadata=fact.metadata,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            fact.id = orm.id
            logger.info("knowledge.fact_added", subject_type=fact.subject_type, predicate=fact.predicate)
            return fact

    async def add_edge(self, edge: KnowledgeEdge) -> KnowledgeEdge:
        async with self._sessions.session() as session:
            orm = KnowledgeEdgeORM(
                from_subject_type=edge.from_subject_type,
                from_subject_id=edge.from_subject_id,
                to_subject_type=edge.to_subject_type,
                to_subject_id=edge.to_subject_id,
                relation=edge.relation,
                weight=edge.weight,
                evidence_ids=edge.evidence_ids,
                metadata=edge.metadata,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            edge.id = orm.id
            return edge

    async def facts_for_subject(self, subject_type: str, subject_id: int) -> list[KnowledgeFact]:
        async with self._sessions.session() as session:
            result = await session.execute(
                select(KnowledgeFactORM).where(
                    KnowledgeFactORM.subject_type == subject_type,
                    KnowledgeFactORM.subject_id == subject_id,
                )
            )
            return [self._fact_to_entity(orm) for orm in result.scalars().all()]

    async def neighbors(self, subject_type: str, subject_id: int, relation: str | None = None) -> list[KnowledgeEdge]:
        async with self._sessions.session() as session:
            query = select(KnowledgeEdgeORM).where(
                KnowledgeEdgeORM.from_subject_type == subject_type,
                KnowledgeEdgeORM.from_subject_id == subject_id,
            )
            if relation:
                query = query.where(KnowledgeEdgeORM.relation == relation)
            result = await session.execute(query)
            return [self._edge_to_entity(orm) for orm in result.scalars().all()]

    @staticmethod
    def _fact_to_entity(orm: KnowledgeFactORM) -> KnowledgeFact:
        return KnowledgeFact(
            id=orm.id,
            subject_type=orm.subject_type,
            subject_id=orm.subject_id,
            predicate=orm.predicate,
            obj=orm.obj,
            evidence_ids=orm.evidence_ids or [],
            confidence=orm.confidence,
            metadata=orm.meta or {},
        )

    @staticmethod
    def _edge_to_entity(orm: KnowledgeEdgeORM) -> KnowledgeEdge:
        return KnowledgeEdge(
            id=orm.id,
            from_subject_type=orm.from_subject_type,
            from_subject_id=orm.from_subject_id,
            to_subject_type=orm.to_subject_type,
            to_subject_id=orm.to_subject_id,
            relation=orm.relation,
            weight=orm.weight,
            evidence_ids=orm.evidence_ids or [],
            metadata=orm.meta or {},
        )
