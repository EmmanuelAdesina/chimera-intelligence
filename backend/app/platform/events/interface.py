"""Event bus interface.

Principle 4: Modules never call each other directly.
They publish events.
"""

from typing import Callable, Coroutine, Protocol

from app.platform.contracts.events import Event

Handler = Callable[[Event], Coroutine[None, None, None]]


class EventBus(Protocol):
    """Stable contract for event distribution."""

    async def publish(self, event: Event) -> None:
        """Publish an event to all subscribers."""
        ...

    def subscribe(self, event_type: str, handler: Handler) -> None:
        """Subscribe a handler to an event type."""
        ...

    def unsubscribe(self, event_type: str, handler: Handler) -> None:
        """Unsubscribe a handler."""
        ...
