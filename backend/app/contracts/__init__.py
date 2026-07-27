"""Truly global contracts.

Only things with NO single domain owner live here: the base event envelope,
the event bus port, the capability snapshot interchange, and the extension-point
ports for plugin families (collectors, notification) so those packages can be
swapped or deleted without touching the application or domain layers.

Everything business-specific belongs in `domain/<name>/contracts/`.
"""

from app.contracts.events import Event, TraceContext
from app.contracts.bus import EventBus, Handler
from app.contracts.capabilities import (
    CapabilitySnapshot,
    CAPABILITY_CHANGED_EVENT,
)
from app.contracts.collectors import Collector, CollectorRegistryPort
from app.contracts.notification import (
    NotificationMessage,
    Notifier,
    NotifierRegistryPort,
)

__all__ = [
    "Event",
    "TraceContext",
    "EventBus",
    "Handler",
    "CapabilitySnapshot",
    "CAPABILITY_CHANGED_EVENT",
    "Collector",
    "CollectorRegistryPort",
    "NotificationMessage",
    "Notifier",
    "NotifierRegistryPort",
]
