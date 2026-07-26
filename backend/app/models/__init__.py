<<<<<<< HEAD
"""Database models package."""

from backend.app.models.company import CompanyIntelligence
from backend.app.models.history import ProgramSnapshot
from backend.app.models.notification import NotificationLog
from backend.app.models.portfolio import PortfolioEntry, ResearchHistoryEntry
from backend.app.models.program import Program
from backend.app.models.ranking import Ranking
from backend.app.models.scope import Scope

__all__ = [
    "CompanyIntelligence",
    "ProgramSnapshot",
    "NotificationLog",
    "PortfolioEntry",
    "ResearchHistoryEntry",
    "Program",
    "Ranking",
    "Scope",
]
=======
"""SQLAlchemy ORM models (Program, Company, Scope, Ranking).

Empty in Milestone 1. Models are introduced incrementally alongside
the feature that first needs them, starting with Program + Scope in
Milestone 2.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
