"""Company persistence ports."""

from typing import Protocol, runtime_checkable

from app.domain.company.entities.company import Company


@runtime_checkable
class CompanyRepository(Protocol):
    async def save_company(self, company: Company) -> Company: ...
    async def get_company(self, company_id: int) -> Company | None: ...
    async def search_companies(self, query: str, limit: int = 20) -> list[Company]: ...
