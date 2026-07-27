"""Company-domain contracts: enrichment + persistence ports."""

from app.domain.company.contracts.services import CompanyIntelligence
from app.domain.company.contracts.repository import CompanyRepository

__all__ = ["CompanyIntelligence", "CompanyRepository"]
