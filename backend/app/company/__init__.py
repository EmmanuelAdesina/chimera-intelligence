"""Company intelligence domain."""
from app.company.interface import CompanyIntelligence
from app.company.impl import DefaultCompanyIntelligence
__all__ = ["CompanyIntelligence", "DefaultCompanyIntelligence"]
