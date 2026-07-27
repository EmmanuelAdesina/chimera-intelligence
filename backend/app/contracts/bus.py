"""Global event bus port.

Modules never call each other directly — they publish events. The PORT lives
here (cross-cutting, used by the kernel, application, and domains) so that none
of them need to import an infrastructure implementation. Concrete buses
(``LocalEventBus``, future ``RedisEventBus``) live in ``infrastructure/events/``.
"""

from typing import Callable, Coroutine, Protocol, runtime_checkable

from app.contracts.events import Event

Handler = Callable[[Event], Coroutine[None, None, None]]


@runtime_checkable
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
