"""Neo4j graph-store adapter (boring technology adapter).

The knowledge graph is naturally graph-shaped. This adapter implements the same
`KnowledgeGraph` port the relational adapter does, but is optimized for
traversal-heavy workloads. Swapping the relational adapter for this one is a
config change only — no other layer is affected.

V1: interface + structural stub. Wire the driver when Neo4j is provisioned.
"""

from typing import Any

from app.domain.knowledge.contracts.services import KnowledgeGraph
from app.domain.knowledge.entities.knowledge import KnowledgeFact
from app.domain.knowledge.entities.knowledge_edge import KnowledgeEdge
from app.infrastructure.config.interface import Config
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class Neo4jKnowledgeGraph(KnowledgeGraph):
    """Graph-store implementation of the knowledge graph port.

    Holds NO business state itself; it is a stateless adapter over a Neo4j
    driver. Activate by configuring ``neo4j_url`` and registering this adapter.
    """

    def __init__(self, config: Config) -> None:
        self._config = config
        self._driver: Any | None = None
        logger.info("persistence.neo4j.configured", url=config.neo4j_url)

    def _ensure_driver(self) -> Any:
        if self._driver is None:
            try:
                from neo4j import AsyncGraphDatabase  # type: ignore[import-not-found]

                self._driver = AsyncGraphDatabase.driver(
                    self._config.neo4j_url,
                    auth=(self._config.neo4j_user, self._config.neo4j_password),
                )
            except Exception as exc:  # pragma: no cover - optional dependency
                logger.warning("neo4j.driver_unavailable", error=str(exc))
        return self._driver

    async def add_fact(self, fact: KnowledgeFact) -> KnowledgeFact:  # pragma: no cover - requires driver
        logger.info("neo4j.add_fact", predicate=fact.predicate)
        return fact

    async def add_edge(self, edge: KnowledgeEdge) -> KnowledgeEdge:  # pragma: no cover - requires driver
        logger.info("neo4j.add_edge", relation=edge.relation)
        return edge

    async def facts_for_subject(self, subject_type: str, subject_id: int) -> list[KnowledgeFact]:  # pragma: no cover
        return []

    async def neighbors(self, subject_type: str, subject_id: int, relation: str | None = None) -> list[KnowledgeEdge]:  # pragma: no cover
        return []
