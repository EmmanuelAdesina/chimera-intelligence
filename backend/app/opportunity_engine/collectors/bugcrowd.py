<<<<<<< HEAD
"""Bugcrowd program collector."""

from typing import Any, Dict, List
from structlog import get_logger

from backend.app.opportunity_engine.collectors.base import Collector

logger = get_logger(__name__)


class BugcrowdCollector(Collector):
    """Collector for Bugcrowd bug bounty programs."""

    platform_name = "bugcrowd"

    async def collect(self) -> List[Dict[str, Any]]:
        """Collect Bugcrowd programs."""
        programs = [
            {
                "name": "Global Retail BugCrowd",
                "platform": "bugcrowd",
                "url": "https://bugcrowd.com/global-retail",
                "status": "active",
                "reward_min": 250,
                "reward_max": 10000,
                "scopes": [
                    {"asset_type": "domain", "value": "*.shopglobal.com", "in_scope": True},
                    {"asset_type": "mobile_app", "value": "ShopGlobal iOS", "in_scope": True},
                ],
                "company": {
                    "name": "Global Retail Group",
                    "industry": "E-Commerce",
                    "products": ["ShopGlobal Web", "ShopGlobal Mobile"],
                    "technologies": ["Java", "Spring Boot", "MySQL", "React"],
                    "security_contact": "security@shopglobal.com",
                    "report_preferences": {"preferred_language": "en"},
                },
                "automation_policy": {
                    "tier": "A",
                    "allowed_testing": "Automated scanning allowed with advisory header",
                    "requires_human_review": True,
                },
            }
        ]
        return [self.normalize(p) for p in programs]

    def normalize(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize raw Bugcrowd program data."""
        return {
            "name": raw_data.get("name"),
            "platform": self.platform_name,
            "url": raw_data.get("url"),
            "status": raw_data.get("status", "active"),
            "reward_min": float(raw_data.get("reward_min", 0.0)),
            "reward_max": float(raw_data.get("reward_max", 0.0)),
            "scopes": raw_data.get("scopes", []),
            "company": raw_data.get("company", {}),
            "automation_policy": raw_data.get("automation_policy", {"tier": "B", "allowed_testing": "Standard", "requires_human_review": True}),
        }
=======
"""Bugcrowd collector.

Not yet implemented — lands in a later milestone, once HackerOne proves out the collector pattern.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
