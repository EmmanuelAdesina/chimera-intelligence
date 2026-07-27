"""Notifier registry.

Principle 2: Hot-swappable notification channels.
"""

from typing import Type

from app.notification.interface import Notifier
from app.infrastructure.logging.structlog_config import get_logger

logger = get_logger(__name__)


class NotifierRegistry:
    """Manages notification channel plugins."""

    def __init__(self) -> None:
        self._notifiers: dict[str, Type[Notifier]] = {}

    def register(self, name: str, notifier_class: Type[Notifier]) -> None:
        self._notifiers[name] = notifier_class
        logger.info("notifier.registered", name=name)

    def build(self, name: str, config: dict | None = None) -> Notifier:
        cls = self._notifiers.get(name)
        if not cls:
            raise KeyError(f"Notifier '{name}' not registered")
        return cls(config or {})

    def list_notifiers(self) -> list[str]:
        return list(self._notifiers.keys())


def default_registry() -> NotifierRegistry:
    from app.notification.telegram import TelegramNotifier
    from app.notification.discord import DiscordNotifier

    registry = NotifierRegistry()
    registry.register("telegram", TelegramNotifier)
    registry.register("discord", DiscordNotifier)
    return registry
