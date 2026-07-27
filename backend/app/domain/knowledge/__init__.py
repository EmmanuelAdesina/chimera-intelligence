"""Knowledge domain — the heart of the platform.

Knowledge is not "another domain alongside the others". Every domain
contributes facts (company, opportunity, history, evidence) and those facts are
promoted into a unified knowledge graph. From that graph, insights and
recommendations are derived.

    Collectors -> Company -> Opportunity -> History -> Evidence
              -> Knowledge -> Insights -> Recommendations
"""

from app.domain.knowledge.entities.knowledge import KnowledgeFact
from app.domain.knowledge.entities.knowledge_edge import KnowledgeEdge

__all__ = ["KnowledgeFact", "KnowledgeEdge"]
