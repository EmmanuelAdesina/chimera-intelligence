"""Composite ranker implementation.

Composes individual factor calculators into a single score.
"""

from app.domain.entities import Program, RankingResult, ScopeAsset
from app.infrastructure.logging.structlog_config import get_logger
import app.opportunity.ranking.factors as factors
from app.opportunity.ranking.interface import Ranker

logger = get_logger(__name__)


class CompositeRanker:
    """Default opportunity scoring engine."""

    async def rank(self, program: Program, scopes: list[ScopeAsset]) -> RankingResult:
        rew_score, rew_reason = factors.reward_potential(program.reward_max, program.reward_min)
        scope_score, scope_reason = factors.scope_size(scopes)
        activity_score, activity_reason = factors.program_activity(program.status)
        tech_score, tech_reason = factors.technology_interest([])
        new_score, new_reason = factors.newness(program.created_at)
        deduction, restriction_reasons = factors.competition_and_restrictions(program.automation_policy)

        raw_score = rew_score + scope_score + activity_score + tech_score + new_score - deduction
        final_score = max(0.0, min(100.0, raw_score))

        reasons: list[str] = []
        for r in [new_reason, rew_reason, scope_reason, tech_reason, activity_reason]:
            if r:
                reasons.append(r)
        reasons.extend(restriction_reasons)

        unique = list(dict.fromkeys(reasons))[:4]

        priority = "low"
        if final_score >= 80:
            priority = "critical"
        elif final_score >= 60:
            priority = "high"
        elif final_score >= 40:
            priority = "medium"

        result = RankingResult(
            program_id=program.id or 0,
            score=round(final_score, 1),
            priority=priority,
            reasoning=unique,
            recommended_action="Investigate high-value targets" if final_score >= 60 else "Monitor for changes",
            factors={
                "reward_potential": rew_score,
                "scope_size": scope_score,
                "program_activity": activity_score,
                "technology_interest": tech_score,
                "newness": new_score,
                "competition_restrictions_penalty": deduction,
            },
        )
        logger.info("ranking.calculated", program=program.name, score=result.score, priority=priority)
        return result
