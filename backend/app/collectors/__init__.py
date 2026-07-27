"""Collectors — drop-in plugin family.

A new collector is a single file dropped here (or in an external package exposing
a `chimera.plugins` entry point), registered once, and restarted. No edits to
Opportunity, Search, Workers, API, or Platform are required.

Each collector implements the global `Collector` port from `app.contracts`, so
this package can be deleted/replaced wholesale without touching any other layer.
"""

from app.collectors.registry import CollectorRegistry, default_registry
from app.contracts.collectors import Collector

__all__ = ["Collector", "CollectorRegistry", "default_registry"]
