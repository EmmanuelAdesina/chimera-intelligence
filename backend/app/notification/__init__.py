"""Notification domain."""
from app.notification.interface import Notifier
from app.notification.registry import NotifierRegistry, default_registry
__all__ = ["Notifier", "NotifierRegistry", "default_registry"]
