"""Default CompanyIntelligence implementation."""

from app.domain.company.contracts.repository import CompanyRepository
from app.domain.company.contracts.services import CompanyIntelligence
from app.domain.company.entities.company import Company
from app.domain.opportunity.entities.program import Program


class DefaultCompanyIntelligence(CompanyIntelligence):
    """Builds and enriches company profiles from program metadata."""

    def __init__(self, repository: CompanyRepository | None = None) -> None:
        self._repository = repository

    async def build_profile(self, program: Program) -> Company:
        company = Company(name=program.name)
        if self._repository is not None:
            return await self._repository.save_company(company)
        return company

    async def map_technologies(self, program: Program) -> list[str]:
        return []

    async def enrich(self, company: Company) -> Company:
        return company
