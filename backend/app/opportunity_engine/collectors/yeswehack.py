<<<<<<< HEAD
"""YesWeHack program collector."""

from typing import Any, Dict, List
from structlog import get_logger

from backend.app.opportunity_engine.collectors.base import Collector

logger = get_logger(__name__)


class YesWeHackCollector(Collector):
    """Collector for YesWeHack bug bounty programs."""

    platform_name = "yeswehack"

    async def collect(self) -> List[Dict[str, Any]]:
        """Collect YesWeHack programs."""
        programs = [
            {
                "name": "SaaSify YesWeHack",
                "platform": "yeswehack",
                "url": "https://yeswehack.com/programs/saasify",
                "status": "active",
                "reward_min": 300,
                "reward_max": 12000,
                "scopes": [
                    {"asset_type": "domain", "value": "*.saasify.io", "in_scope": True},
                    {"asset_type": "mobile_app", "value": "SaaSify Mobile", "in_scope": True},
                ],
                "company": {
                    "name": "SaaSify SAS",
                    "industry": "Enterprise Software",
                    "products": ["SaaSify Suite"],
                    "technologies": ["Ruby on Rails", "PostgreSQL", "Redis", "Vue.js"],
                    "security_contact": "security@saasify.io",
                    "report_preferences": {"preferred_language": "fr"},
                },
                "automation_policy": {
                    "tier": "A",
                    "allowed_testing": "Automation permitted",
                    "requires_human_review": True,
                },
            }
        ]
        return [self.normalize(p) for p in programs]

    def normalize(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize YesWeHack program."""
        return {
            "name": raw_data.get("name"),
            "platform": self.platform_name,
            "url": raw_data.get("url"),
            "status": raw_data.get("status", "active"),
            "reward_min": float(raw_data.get("reward_min", 0.0)),
            "reward_max": float(raw_data.get("reward_max", 0.0)),
            "scopes": raw_data.get("scopes", []),
            "company": raw_data.get("company", {}),
            "automation_policy": raw_data.get("automation_policy", {"tier": "A", "allowed_testing": "Automation permitted", "requires_human_review": True}),
        }
=======
"""YesWeHack collector.

Not yet implemented — lands in a later milestone, once HackerOne proves out the collector pattern.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
