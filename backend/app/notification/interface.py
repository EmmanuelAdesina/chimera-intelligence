"""Notifier interface."""

from typing import Protocol

from app.platform.contracts.models import NotificationMessage


class Notifier(Protocol):
    """Dispatches alerts to external channels."""

    @property
    def channel_name(self) -> str: ...

    async def send(self, message: NotificationMessage) -> bool: ...
