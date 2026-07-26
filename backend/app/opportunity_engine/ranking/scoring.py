<<<<<<< HEAD
"""Opportunity Scoring engine."""

from typing import Any, Dict, List
from backend.app.opportunity_engine.ranking.factors import RankingFactors


class OpportunityScorer:
    """Calculates composite opportunity scores and rationale for bug bounty programs."""

    @classmethod
    def score_program(cls, program: Dict[str, Any], company: Dict[str, Any], scopes: List[Dict[str, Any]], automation_policy: Dict[str, Any]) -> Dict[str, Any]:
        """Compute Opportunity Score = Reward Potential + Scope Size + Program Activity + Technology Interest + Newness - Competition - Restrictions."""
        reward_max = float(program.get("reward_max", 0.0))
        reward_min = float(program.get("reward_min", 0.0))

        rew_score, rew_reason = RankingFactors.calculate_reward_potential(reward_max, reward_min)
        scope_score, scope_reason = RankingFactors.calculate_scope_size(scopes)
        activity_score, activity_reason = RankingFactors.calculate_program_activity(program)
        techs = company.get("technologies", [])
        tech_score, tech_reason = RankingFactors.calculate_technology_interest(techs)
        new_score, new_reason = RankingFactors.calculate_newness(program.get("created_date"))
        deduction, restriction_reasons = RankingFactors.calculate_competition_and_restrictions(automation_policy)

        raw_score = rew_score + scope_score + activity_score + tech_score + new_score - deduction
        final_score = max(0.0, min(100.0, raw_score))

        reasons = []
        if new_reason:
            reasons.append(new_reason)
        if rew_reason:
            reasons.append(rew_reason)
        if scope_reason:
            reasons.append(scope_reason)
        if tech_reason:
            reasons.append(tech_reason)
        reasons.extend(restriction_reasons)

        # Ensure uniqueness and quality of reasons
        unique_reasons = list(dict.fromkeys(reasons))[:4]

        factors_breakdown = {
            "reward_potential": rew_score,
            "scope_size": scope_score,
            "program_activity": activity_score,
            "technology_interest": tech_score,
            "newness": new_score,
            "competition_restrictions_penalty": deduction,
        }

        return {
            "program": program.get("name"),
            "score": round(final_score, 1),
            "reason": unique_reasons,
            "factors": factors_breakdown,
        }
=======
"""Opportunity scoring algorithm — combines factors into a score, reasoning, and priority.

Not yet implemented — lands in Milestone 4 (Leverage).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
