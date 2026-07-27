"""ScopeParser domain service port + default implementation."""

from typing import Protocol, runtime_checkable

from app.domain.opportunity.entities.scope_asset import ScopeAsset

VALID_ASSET_TYPES = {
    "domain", "wildcard", "mobile_app", "desktop_app",
    "api", "cidr", "url", "cloud_asset", "exclusion",
}


@runtime_checkable
class ScopeParser(Protocol):
    """Normalizes platform-specific scope into typed assets."""

    def parse(self, raw_scopes: list[dict], program_id: int) -> list[ScopeAsset]: ...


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
        return assets
