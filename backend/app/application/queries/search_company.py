"""Query: search companies by name/industry."""

from typing import Any

from app.domain.company.contracts.repository import CompanyRepository
from app.domain.company.entities.company import Company


async def run(repository: CompanyRepository, query: str, limit: int = 20, **_: Any) -> list[Company]:
    return await repository.search_companies(query, limit)
