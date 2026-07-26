<<<<<<< HEAD
"""Program parser module."""

from typing import Any, Dict
from backend.app.opportunity_engine.parser.scope_parser import ScopeParser


class ProgramParser:
    """Parses raw program payload into structured Chimera format."""

    @staticmethod
    def parse(raw_program: Dict[str, Any]) -> Dict[str, Any]:
        """Parse program metadata and normalize scopes."""
        scopes = ScopeParser.parse_scope_items(raw_program.get("scopes", []))
        return {
            "name": raw_program.get("name"),
            "platform": raw_program.get("platform"),
            "url": raw_program.get("url"),
            "status": raw_program.get("status", "active"),
            "reward_min": float(raw_program.get("reward_min", 0.0)),
            "reward_max": float(raw_program.get("reward_max", 0.0)),
            "scopes": scopes,
            "company": raw_program.get("company", {}),
            "automation_policy": raw_program.get("automation_policy", {
                "tier": "B",
                "allowed_testing": "Standard testing permitted",
                "requires_human_review": True,
            }),
        }
=======
"""Normalizes raw collector output into the internal program schema.

Not yet implemented — lands in Milestone 2 (Collectors).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
