"""Default scope parser implementation."""

from app.platform.contracts.models import ScopeAsset
from app.platform.logging.structlog_config import get_logger
from app.opportunity.scope.interface import ScopeParser

logger = get_logger(__name__)

VALID_ASSET_TYPES = {
    "domain", "wildcard", "mobile_app", "desktop_app",
    "api", "cidr", "url", "cloud_asset", "exclusion",
}


class DefaultScopeParser:
    """Normalizes raw scope entries into typed assets."""

    def parse(self, raw_scopes: list[dict], program_id: int) -> list[ScopeAsset]:
        assets: list[ScopeAsset] = []
        for raw in raw_scopes:
            asset_type = raw.get("asset_type", "domain")
            if asset_type not in VALID_ASSET_TYPES:
                asset_type = "domain"
            assets.append(ScopeAsset(
                program_id=program_id,
                asset_type=asset_type,
                value=raw.get("value", ""),
                in_scope=raw.get("in_scope", True),
                description=raw.get("description"),
            ))
        logger.info("scope.parsed", program_id=program_id, count=len(assets))
        return assets
