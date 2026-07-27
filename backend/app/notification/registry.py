"""Notifier registry."""

from typing import Any, Type

from app.contracts.notification import Notifier, NotifierRegistryPort
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class NotifierRegistry(NotifierRegistryPort):
    """Registry of notification channels, resolved by name at runtime."""

    def __init__(self) -> None:
        self._notifiers: dict[str, Type[Notifier]] = {}

    def register(self, name: str, notifier: Type[Notifier] | Notifier) -> None:
        if isinstance(notifier, type):
            self._notifiers[name] = notifier
        else:
            instance = notifier
            self._notifiers[name] = type(  # type: ignore[assignment]
                f"{name}Instance",
                (),
                {"channel_name": instance.channel_name, "send": instance.send},
            )
        logger.info("notifier.registered", name=name)

    def build(self, name: str, config: dict[str, Any] | None = None) -> Notifier:
        cls = self._notifiers.get(name)
        if not cls:
            raise KeyError(f"Notifier '{name}' not registered")
        return cls(config or {})

    def list_notifiers(self) -> list[str]:
        return list(self._notifiers.keys())


def default_registry() -> NotifierRegistry:
    """Factory: pre-configured registry with all built-in channels."""
    from app.notification.telegram import TelegramNotifier
    from app.notification.discord import DiscordNotifier

    registry = NotifierRegistry()
    registry.register("telegram", TelegramNotifier)
    registry.register("discord", DiscordNotifier)
    return registry
