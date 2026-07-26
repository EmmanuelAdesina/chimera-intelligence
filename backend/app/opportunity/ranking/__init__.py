"""Ranking package."""
from app.opportunity.ranking.interface import Ranker
from app.opportunity.ranking.composite import CompositeRanker
from app.opportunity.ranking import factors
__all__ = ["Ranker", "CompositeRanker", "factors"]
