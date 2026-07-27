"""Ranker port — the opportunity domain's scoring contract."""

from typing import Protocol, runtime_checkable

from app.domain.opportunity.entities.program import Program
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.value_objects.ranking_result import RankingResult


@runtime_checkable
class Ranker(Protocol):
    """Calculates an opportunity score for a program + its scope."""

    async def rank(self, program: Program, scopes: list[ScopeAsset]) -> RankingResult: ...
