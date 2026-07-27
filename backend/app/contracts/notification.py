"""Global notification contract.

The notification package is a hot-swappable plugin family. Its contract lives
here so the application layer can build and dispatch notifications without
importing the ``notification`` package at all — satisfying the modularity test:
"delete ``notification/`` and replace it without touching Company, Opportunity,
or Knowledge."
"""

from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel, Field


class NotificationMessage(BaseModel):
    """Channel-agnostic notification payload."""

    channel: str
    title: str
    body: str
    metadata: dict[str, Any] = Field(default_factory=dict)


@runtime_checkable
class Notifier(Protocol):
    """Dispatches alerts to a single external channel."""

    channel_name: str

    async def send(self, message: NotificationMessage) -> bool: ...


@runtime_checkable
class NotifierRegistryPort(Protocol):
    """Registry of notification channels, resolved by name at runtime."""

    def register(self, name: str, notifier: type[Notifier] | Notifier) -> None: ...
    def build(self, name: str, config: dict[str, Any] | None = None) -> Notifier: ...
    def list_notifiers(self) -> list[str]: ...
