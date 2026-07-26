<<<<<<< HEAD
"""Ranking factors computation."""

from typing import Any, Dict, List, Tuple


class RankingFactors:
    """Computes individual factors for opportunity scoring."""

    @staticmethod
    def calculate_reward_potential(reward_max: float, reward_min: float) -> Tuple[float, str | None]:
        """Score reward potential (0 to 30 points)."""
        max_val = max(reward_max, reward_min, 0.0)
        if max_val >= 20000:
            return 30.0, "High rewards ($20k+ max payout)"
        elif max_val >= 10000:
            return 24.0, "Substantial rewards ($10k+ max payout)"
        elif max_val >= 5000:
            return 18.0, "Moderate rewards ($5k+ max payout)"
        elif max_val > 0:
            return 10.0, "Standard bounty payouts"
        return 5.0, "VDP (No monetary rewards)"

    @staticmethod
    def calculate_scope_size(scopes: List[Dict[str, Any]]) -> Tuple[float, str | None]:
        """Score scope size and surface area (0 to 25 points)."""
        in_scope_assets = [s for s in scopes if s.get("in_scope", True)]
        count = len(in_scope_assets)
        api_count = sum(1 for s in in_scope_assets if s.get("asset_type") == "api")
        mobile_count = sum(1 for s in in_scope_assets if s.get("asset_type") == "mobile_app")

        score = min(25.0, float(count * 3.5))
        reasons = []
        if api_count > 0:
            score += 5.0
            reasons.append("Large API surface")
        if mobile_count > 0:
            score += 3.0
            reasons.append("Mobile app attack surface")
        if count >= 5:
            reasons.append(f"Extensive scope ({count} assets)")
        elif count > 0:
            reasons.append(f"Target scope ({count} assets)")

        return min(25.0, score), reasons[0] if reasons else None

    @staticmethod
    def calculate_program_activity(program_data: Dict[str, Any]) -> Tuple[float, str | None]:
        """Score program activity & engagement (0 to 15 points)."""
        status = program_data.get("status", "active")
        if status == "active":
            return 15.0, "Active bounty program"
        return 5.0, "Program status: restricted/paused"

    @staticmethod
    def calculate_technology_interest(technologies: List[str]) -> Tuple[float, str | None]:
        """Score technology interest / attack surface desirability (0 to 15 points)."""
        high_value_techs = {"python", "go", "node.js", "graphql", "kubernetes", "typescript", "ruby on rails", "java"}
        matched = [t for t in technologies if t.lower() in high_value_techs]
        if len(matched) >= 2:
            return 15.0, f"High-interest tech stack ({', '.join(matched[:2])})"
        elif len(matched) == 1:
            return 10.0, f"Desired tech stack ({matched[0]})"
        return 5.0, "Standard technology stack"

    @staticmethod
    def calculate_newness(created_date: Any) -> Tuple[float, str | None]:
        """Score newness of program (0 to 15 points)."""
        # For evaluation/demo, programs are treated as recently launched or established
        return 12.0, "Recently launched / updated program"

    @staticmethod
    def calculate_competition_and_restrictions(automation_policy: Dict[str, Any]) -> Tuple[float, List[str]]:
        """Deduct points for competition and strict testing restrictions (0 to 20 deduction)."""
        deduction = 0.0
        reasons = []
        tier = automation_policy.get("tier", "B")
        if tier == "C":
            deduction += 10.0
            reasons.append("Strict testing restrictions (Manual only)")
        elif tier == "A":
            deduction += 0.0
        else:
            deduction += 5.0
            reasons.append("Moderate testing restrictions")
        return deduction, reasons
=======
"""Individual scoring factors (reward, scope size, activity, tech diversity, competition, ...).

Not yet implemented — lands in Milestone 4 (Leverage).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
