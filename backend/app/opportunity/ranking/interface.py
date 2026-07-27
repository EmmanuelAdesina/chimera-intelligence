"""Ranker interface."""

from typing import Protocol

from app.domain.entities import Program, RankingResult, ScopeAsset


class Ranker(Protocol):
    """Calculates opportunity scores."""

    async def rank(self, program: Program, scopes: list[ScopeAsset]) -> RankingResult: ...
