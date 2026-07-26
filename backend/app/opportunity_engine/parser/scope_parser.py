<<<<<<< HEAD
"""Scope Intelligence Parser Engine."""

from typing import Any, Dict, List, Union


class ScopeParser:
    """Converts disparate platform scope formats into Chimera's unified asset representation."""

    @staticmethod
    def parse_asset_type(raw_value: str, raw_type: str = "") -> str:
        """Determine normalized asset type from string or type hints."""
        val_lower = raw_value.lower()
        type_lower = raw_type.lower()

        if "android" in type_lower or "ios" in type_lower or "mobile" in type_lower or "app" in val_lower:
            return "mobile_app"
        if "api" in type_lower or "api." in val_lower or "/v1" in val_lower or "/v2" in val_lower:
            return "api"
        if "/" in val_lower and ("." in val_lower or ":" in val_lower) and any(c.isdigit() for c in val_lower) and not val_lower.startswith("http"):
            return "ip_range"
        if "exclusion" in type_lower or type_lower == "out_of_scope":
            return "exclusion"
        return "domain"

    @classmethod
    def parse_scope_items(cls, raw_scopes: List[Union[str, Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """Parse raw scope inputs into normalized assets."""
        assets = []
        for item in raw_scopes:
            if isinstance(item, str):
                val = item.strip()
                in_scope = not val.lower().startswith("exclude")
                if in_scope:
                    cleaned_val = val.replace("exclude:", "").strip()
                else:
                    cleaned_val = val
                asset_type = cls.parse_asset_type(cleaned_val)
                assets.append({
                    "asset_type": asset_type,
                    "value": cleaned_val,
                    "in_scope": in_scope,
                })
            elif isinstance(item, dict):
                val = str(item.get("value", "")).strip()
                raw_type = str(item.get("asset_type", item.get("type", "")))
                in_scope = bool(item.get("in_scope", True))
                asset_type = cls.parse_asset_type(val, raw_type)
                assets.append({
                    "asset_type": asset_type,
                    "value": val,
                    "in_scope": in_scope,
                })
        return assets

    @classmethod
    def to_internal_representation(cls, raw_scopes: List[Union[str, Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """Alias for parse_scope_items."""
        return cls.parse_scope_items(raw_scopes)
=======
"""Normalizes platform-specific scope text into the internal asset schema.

Not yet implemented — lands in Milestone 2 (Collectors).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
