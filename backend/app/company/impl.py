"""Default company intelligence implementation."""

from app.platform.contracts.models import Company, Program
from app.platform.logging.structlog_config import get_logger
from app.company.interface import CompanyIntelligence

logger = get_logger(__name__)


class DefaultCompanyIntelligence:
    """Builds company profiles from program metadata."""

    async def build_profile(self, program: Program) -> Company:
        logger.info("company.build_profile", program=program.name)
        return Company(name=program.name)

    async def map_technologies(self, program: Program) -> list[str]:
        logger.info("company.map_technologies", program=program.name)
        return []
