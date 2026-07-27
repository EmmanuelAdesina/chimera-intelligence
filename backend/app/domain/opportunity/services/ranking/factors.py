"""Individual ranking factor calculators.

Composition over inheritance: each factor is a small, focused function.
"""

from datetime import datetime, timezone
from typing import Any

from app.domain.opportunity.entities.scope_asset import ScopeAsset


def reward_potential(reward_max: float | None, reward_min: float | None) -> tuple[float, str | None]:
    max_val = max(reward_max or 0.0, reward_min or 0.0)
    if max_val >= 20000:
        return 30.0, "High rewards ($20k+ max payout)"
    if max_val >= 10000:
        return 24.0, "Substantial rewards ($10k+ max payout)"
    if max_val >= 5000:
        return 18.0, "Moderate rewards ($5k+ max payout)"
    if max_val > 0:
        return 10.0, "Standard bounty payouts"
    return 5.0, "VDP (No monetary rewards)"


def scope_size(scopes: list[ScopeAsset]) -> tuple[float, str | None]:
    in_scope = [s for s in scopes if s.in_scope]
    count = len(in_scope)
    api_count = sum(1 for s in in_scope if s.asset_type == "api")
    mobile_count = sum(1 for s in in_scope if s.asset_type == "mobile_app")

    score = min(25.0, float(count * 3.5))
    reasons: list[str] = []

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

    return min(35.0, score), reasons[0] if reasons else None


def program_activity(status: str) -> tuple[float, str | None]:
    if status == "active":
        return 15.0, "Active bounty program"
    return 5.0, "Program status: restricted/paused"


def technology_interest(technologies: list[str]) -> tuple[float, str | None]:
    high_value = {"python", "go", "node.js", "graphql", "kubernetes", "typescript", "ruby on rails", "java"}
    matched = [t for t in technologies if t.lower() in high_value]
    if len(matched) >= 2:
        return 15.0, f"High-interest tech stack ({', '.join(matched[:2])})"
    if len(matched) == 1:
        return 10.0, f"Desired tech stack ({matched[0]})"
    return 5.0, "Standard technology stack"


def newness(created_at: datetime | None) -> tuple[float, str | None]:
    if created_at is None:
        return 12.0, "Recently launched / updated program"
    age_days = (datetime.now(timezone.utc) - created_at).days
    if age_days < 30:
        return 15.0, "Very new program (< 30 days)"
    if age_days < 90:
        return 12.0, "Recently launched program"
    if age_days < 365:
        return 8.0, "Established program"
    return 5.0, "Mature program"


def competition_and_restrictions(automation_policy: dict[str, Any]) -> tuple[float, list[str]]:
    deduction = 0.0
    reasons: list[str] = []
    tier = automation_policy.get("tier", "B")
    if tier == "C":
        deduction += 10.0
        reasons.append("Strict testing restrictions (Manual only)")
    elif tier == "B":
        deduction += 5.0
        reasons.append("Moderate testing restrictions")
    return deduction, reasons
