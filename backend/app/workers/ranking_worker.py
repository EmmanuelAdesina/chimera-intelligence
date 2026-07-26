<<<<<<< HEAD
"""Ranking background worker."""

from typing import Any, Dict, List
from structlog import get_logger
from backend.app.opportunity_engine.ranking.scoring import OpportunityScorer

logger = get_logger(__name__)


class RankingWorker:
    """Worker responsible for calculating and updating opportunity scores."""

    @staticmethod
    def process_ranking(program: Dict[str, Any], company: Dict[str, Any], scopes: List[Dict[str, Any]], automation_policy: Dict[str, Any]) -> Dict[str, Any]:
        """Compute and return opportunity ranking for a program."""
        ranking_result = OpportunityScorer.score_program(program, company, scopes, automation_policy)
        logger.info("ranking_calculated", program=ranking_result["program"], score=ranking_result["score"])
        return ranking_result
=======
"""Background worker that recalculates opportunity scores after changes are detected.

Not yet implemented — lands in Milestone 5 (Automation).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
