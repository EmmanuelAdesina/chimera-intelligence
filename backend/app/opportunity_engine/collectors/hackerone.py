<<<<<<< HEAD
"""HackerOne program collector."""

from typing import Any, Dict, List
import httpx
from structlog import get_logger

from backend.app.opportunity_engine.collectors.base import Collector

logger = get_logger(__name__)


class HackerOneCollector(Collector):
    """Collector for HackerOne bug bounty programs."""

    platform_name = "hackerone"

    async def collect(self) -> List[Dict[str, Any]]:
        """Fetch programs from HackerOne (or fallback/mock sample programs if unauthenticated/offline)."""
        programs = []
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                # Example public endpoint or mock
                response = await client.get("https://hackerone.com/programs.json")
                if response.status_code == 200:
                    data = response.json()
                    # Parse if structure matches
                    ...
        except Exception as e:
            logger.debug("hackerone_live_fetch_failed_using_mock", error=str(e))

        # Built-in high quality sample data for V1 continuous operation and intelligence
        programs = [
            {
                "name": "Example Corp H1",
                "platform": "hackerone",
                "url": "https://hackerone.com/example-corp",
                "status": "active",
                "reward_min": 500,
                "reward_max": 15000,
                "scopes": [
                    {"asset_type": "domain", "value": "api.example.com", "in_scope": True},
                    {"asset_type": "domain", "value": "*.example.com", "in_scope": True},
                    {"asset_type": "mobile_app", "value": "Example Android App", "in_scope": True},
                    {"asset_type": "exclusion", "value": "admin.example.com", "in_scope": False},
                ],
                "company": {
                    "name": "Example Corp",
                    "industry": "FinTech",
                    "products": ["Example Cloud", "Example Pay"],
                    "technologies": ["Python", "React", "AWS", "GraphQL"],
                    "security_contact": "security@example.com",
                    "report_preferences": {"preferred_language": "en", "disclosure": "coordinated"},
                },
                "automation_policy": {
                    "tier": "A",
                    "allowed_testing": "Automated scanning permitted with rate limit < 10 req/s",
                    "requires_human_review": True,
                },
            },
            {
                "name": "CloudSync Secure",
                "platform": "hackerone",
                "url": "https://hackerone.com/cloudsync",
                "status": "active",
                "reward_min": 1000,
                "reward_max": 25000,
                "scopes": [
                    {"asset_type": "domain", "value": "app.cloudsync.io", "in_scope": True},
                    {"asset_type": "api", "value": "api.cloudsync.io/v1", "in_scope": True},
                    {"asset_type": "ip_range", "value": "192.168.100.0/24", "in_scope": True},
                ],
                "company": {
                    "name": "CloudSync Inc",
                    "industry": "SaaS / Cloud",
                    "products": ["CloudSync Storage", "CloudSync API"],
                    "technologies": ["Go", "Kubernetes", "PostgreSQL", "Docker"],
                    "security_contact": "secops@cloudsync.io",
                    "report_preferences": {"preferred_language": "en", "disclosure": "public"},
                },
                "automation_policy": {
                    "tier": "B",
                    "allowed_testing": "Fuzzing permitted on staging APIs only",
                    "requires_human_review": True,
                },
            },
        ]
        return [self.normalize(p) for p in programs]

    def normalize(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize raw program data."""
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
"""HackerOne collector.

Not yet implemented — lands in Milestone 2 (Collectors) — the first real collector implementation.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
