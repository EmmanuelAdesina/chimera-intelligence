<<<<<<< HEAD
"""Report context builder for future Chimera reporting."""

from typing import Any, Dict


class ReportContextBuilder:
    """Builds context profiles required for future vulnerability reporting engines."""

    @staticmethod
    def build_context(company_name: str, tech_stack: list, preferences: Dict[str, Any]) -> Dict[str, Any]:
        """Generate structured reporting context."""
        return {
            "company": company_name,
            "target_tech_stack": tech_stack,
            "disclosure_preferences": preferences.get("disclosure", "coordinated"),
            "preferred_language": preferences.get("preferred_language", "en"),
            "context_ready": True,
        }
=======
"""Assembles company context for future report generation.

Not yet implemented — lands in Milestone 3 (Intelligence).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
