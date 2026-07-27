"""Company-domain service ports."""

from typing import Protocol, runtime_checkable

from app.domain.company.entities.company import Company
from app.domain.opportunity.entities.program import Program


@runtime_checkable
class CompanyIntelligence(Protocol):
    """Builds and enriches company profiles."""

    async def build_profile(self, program: Program) -> Company: ...
    async def map_technologies(self, program: Program) -> list[str]: ...
    async def enrich(self, company: Company) -> Company: ...
