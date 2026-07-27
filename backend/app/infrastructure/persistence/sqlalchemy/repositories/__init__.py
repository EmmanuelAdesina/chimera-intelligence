"""SQLAlchemy repository adapters — one per aggregate.

Each adapter implements the matching domain repository port by translating
between ORM rows and domain entities. Infrastructure depends on the domain
ports/entities (inward); the domain never depends on these adapters.
"""

from app.infrastructure.persistence.sqlalchemy.repositories.program_repository import (
    SqlAlchemyProgramRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.scope_repository import (
    SqlAlchemyScopeRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.company_repository import (
    SqlAlchemyCompanyRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.ranking_repository import (
    SqlAlchemyRankingRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.portfolio_repository import (
    SqlAlchemyPortfolioRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.history_repository import (
    SqlAlchemyHistoryRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.evidence_repository import (
    SqlAlchemyEvidenceRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.knowledge_repository import (
    SqlAlchemyKnowledgeRepository,
)
from app.infrastructure.persistence.sqlalchemy.repositories.capability_repository import (
    SqlAlchemyCapabilityRepository,
)

__all__ = [
    "SqlAlchemyProgramRepository",
    "SqlAlchemyScopeRepository",
    "SqlAlchemyCompanyRepository",
    "SqlAlchemyRankingRepository",
    "SqlAlchemyPortfolioRepository",
    "SqlAlchemyHistoryRepository",
    "SqlAlchemyEvidenceRepository",
    "SqlAlchemyKnowledgeRepository",
    "SqlAlchemyCapabilityRepository",
]
