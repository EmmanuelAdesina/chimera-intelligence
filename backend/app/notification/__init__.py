"""Notification — hot-swappable plugin family.

Implements the global `Notifier` / `NotifierRegistryPort` contracts. Because the
application layer depends only on those global contracts, this entire package can
be deleted and replaced with another implementation without touching Company,
Opportunity, Knowledge, or any handler.
"""

from app.contracts.notification import Notifier, NotifierRegistryPort
from app.notification.registry import NotifierRegistry, default_registry

__all__ = ["Notifier", "NotifierRegistryPort", "NotifierRegistry", "default_registry"]
