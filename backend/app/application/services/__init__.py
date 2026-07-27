"""Shared default implementations of domain ports (repository-backed).

One file per service. These are NOT business rules — they are thin orchestration
over repositories. Pure business logic lives in `domain/<x>/services/`.
"""

from app.application.services.company_service import DefaultCompanyIntelligence
from app.application.services.history_service import PersistenceBackedHistory
from app.application.services.portfolio_service import DefaultPortfolioManager
from app.application.services.evidence_service import DefaultEvidenceRecorder
from app.application.services.insight_service import DefaultInsightEngine
from app.application.services.recommendation_service import DefaultRecommendationEngine
from app.application.services.knowledge_promotion import promote_evidence_to_knowledge

__all__ = [
    "DefaultCompanyIntelligence",
    "PersistenceBackedHistory",
    "DefaultPortfolioManager",
    "DefaultEvidenceRecorder",
    "DefaultInsightEngine",
    "DefaultRecommendationEngine",
    "promote_evidence_to_knowledge",
]
