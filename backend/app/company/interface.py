"""Company intelligence interface."""

from typing import Protocol

from app.platform.contracts.models import Company, Program


class CompanyIntelligence(Protocol):
    """Builds and enriches company profiles."""

    async def build_profile(self, program: Program) -> Company: ...
    async def map_technologies(self, program: Program) -> list[str]: ...
