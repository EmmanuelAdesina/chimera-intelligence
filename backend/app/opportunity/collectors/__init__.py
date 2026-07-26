"""Collectors package."""
from app.opportunity.collectors.interface import Collector
from app.opportunity.collectors.registry import CollectorRegistry, default_registry
__all__ = ["Collector", "CollectorRegistry", "default_registry"]
