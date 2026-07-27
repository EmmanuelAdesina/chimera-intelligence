"""Opportunity domain.

Bug bounty programs, their scope, and opportunity scoring. Collected programs
flow downstream into company, history, evidence, and knowledge.
"""

from app.domain.opportunity.entities.program import Program
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.value_objects.ranking_result import RankingResult
from app.domain.opportunity.value_objects.reward_range import RewardRange

__all__ = ["Program", "ScopeAsset", "RankingResult", "RewardRange"]
