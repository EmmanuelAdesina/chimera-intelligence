"""Scope package."""
from app.opportunity.scope.interface import ScopeParser
from app.opportunity.scope.parser import DefaultScopeParser
__all__ = ["ScopeParser", "DefaultScopeParser"]
