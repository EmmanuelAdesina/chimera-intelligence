"""Collectors package."""

from backend.app.opportunity_engine.collectors.base import Collector
from backend.app.opportunity_engine.collectors.hackerone import HackerOneCollector
from backend.app.opportunity_engine.collectors.bugcrowd import BugcrowdCollector
from backend.app.opportunity_engine.collectors.intigriti import IntigritiCollector
from backend.app.opportunity_engine.collectors.yeswehack import YesWeHackCollector

__all__ = [
    "Collector",
    "HackerOneCollector",
    "BugcrowdCollector",
    "IntigritiCollector",
    "YesWeHackCollector",
]
