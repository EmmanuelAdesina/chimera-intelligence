<<<<<<< HEAD
"""Program Change Detection engine."""

from typing import Any, Dict, List
from structlog import get_logger

logger = get_logger(__name__)


class ChangeDetector:
    """Detects additions, removals, and modifications in program scope and rules."""

    @staticmethod
    def detect_scope_changes(old_scopes: List[Dict[str, Any]], new_scopes: List[Dict[str, Any]]) -> List[str]:
        """Compare old and new scopes and return change logs."""
        old_assets = {(s.get("asset_type"), s.get("value")) for s in old_scopes if s.get("in_scope", True)}
        new_assets = {(s.get("asset_type"), s.get("value")) for s in new_scopes if s.get("in_scope", True)}

        added = new_assets - old_assets
        removed = old_assets - new_assets

        changes = []
        for asset_type, value in added:
            changes.append(f"CHANGE DETECTED\nNew Asset Added ({asset_type}):\n{value}")
            logger.info("new_asset_added", asset_type=asset_type, value=value)

        for asset_type, value in removed:
            changes.append(f"CHANGE DETECTED\nAsset Removed ({asset_type}):\n{value}")
            logger.info("asset_removed", asset_type=asset_type, value=value)

        return changes
=======
"""Program change detection (new/removed assets, reward and policy changes, full history).

Not yet implemented — lands in Milestone 3 (Intelligence).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
