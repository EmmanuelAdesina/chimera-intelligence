"""Monitoring package."""
from app.opportunity.monitoring.interface import ChangeDetector
from app.opportunity.monitoring.detector import DefaultChangeDetector
__all__ = ["ChangeDetector", "DefaultChangeDetector"]
