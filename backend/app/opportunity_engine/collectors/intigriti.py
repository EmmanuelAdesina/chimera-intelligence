<<<<<<< HEAD
"""Intigriti program collector."""

from typing import Any, Dict, List
from structlog import get_logger

from backend.app.opportunity_engine.collectors.base import Collector

logger = get_logger(__name__)


class IntigritiCollector(Collector):
    """Collector for Intigriti bug bounty programs."""

    platform_name = "intigriti"

    async def collect(self) -> List[Dict[str, Any]]:
        """Collect Intigriti programs."""
        programs = [
            {
                "name": "EuroPay Intigriti",
                "platform": "intigriti",
                "url": "https://app.intigriti.com/programs/europay",
                "status": "active",
                "reward_min": 500,
                "reward_max": 20000,
                "scopes": [
                    {"asset_type": "domain", "value": "api.europay.eu", "in_scope": True},
                    {"asset_type": "api", "value": "api.europay.eu/v2", "in_scope": True},
                ],
                "company": {
                    "name": "EuroPay NV",
                    "industry": "Banking",
                    "products": ["EuroPay Gateway"],
                    "technologies": ["Node.js", "TypeScript", "PostgreSQL", "Redis"],
                    "security_contact": "security@europay.eu",
                    "report_preferences": {"preferred_language": "en"},
                },
                "automation_policy": {
                    "tier": "C",
                    "allowed_testing": "Manual testing only; no automated scanners",
                    "requires_human_review": True,
                },
            }
        ]
        return [self.normalize(p) for p in programs]

    def normalize(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Intigriti program."""
        return {
            "name": raw_data.get("name"),
            "platform": self.platform_name,
            "url": raw_data.get("url"),
            "status": raw_data.get("status", "active"),
            "reward_min": float(raw_data.get("reward_min", 0.0)),
            "reward_max": float(raw_data.get("reward_max", 0.0)),
            "scopes": raw_data.get("scopes", []),
            "company": raw_data.get("company", {}),
            "automation_policy": raw_data.get("automation_policy", {"tier": "C", "allowed_testing": "Manual only", "requires_human_review": True}),
        }
=======
"""Intigriti collector.

Not yet implemented — lands in a later milestone, once HackerOne proves out the collector pattern.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
