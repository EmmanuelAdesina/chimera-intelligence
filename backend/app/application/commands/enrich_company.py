"""Command: build/enrich a company profile from a collected program."""

from typing import Any

from app.domain.company.contracts.services import CompanyIntelligence
from app.domain.company.entities.company import Company
from app.domain.opportunity.entities.program import Program
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


async def run(company_intel: CompanyIntelligence, program: Program, **_: Any) -> Company:
    """Build a company profile for the given program."""
    company = await company_intel.build_profile(program)
    logger.info("command.enrich_company.complete", company=company.name)
    return company
