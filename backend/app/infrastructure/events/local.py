"""In-memory event bus implementation.

V1: local async bus. V2: swap to a Redis/Kafka-backed bus via config — no code
changes elsewhere, because everything depends on the global `EventBus` port.
"""

import asyncio

from app.contracts.bus import EventBus, Handler
from app.contracts.events import Event
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class LocalEventBus(EventBus):
    """Async in-memory event bus for single-node deployments."""

    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = {}

    def subscribe(self, event_type: str, handler: Handler) -> None:
        self._handlers.setdefault(event_type, []).append(handler)
        logger.debug("event_bus.subscribe", event_type=event_type, handler=handler.__name__)

    def unsubscribe(self, event_type: str, handler: Handler) -> None:
        if event_type in self._handlers:
            self._handlers[event_type] = [h for h in self._handlers[event_type] if h != handler]

    async def publish(self, event: Event) -> None:
        handlers = self._handlers.get(event.event_type, [])
        if not handlers:
            logger.debug("event_bus.no_handlers", event_type=event.event_type, event_id=event.event_id)
            return

        logger.info(
            "event_bus.publish",
            event_type=event.event_type,
            event_id=event.event_id,
            trace_id=event.trace.trace_id,
            handler_count=len(handlers),
        )

        results = await asyncio.gather(
            *[self._safe_handle(h, event) for h in handlers],
            return_exceptions=True,
        )
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(
                    "event_bus.handler_failed",
                    event_type=event.event_type,
                    handler=handlers[i].__name__,
                    error=str(result),
                )

    async def _safe_handle(self, handler: Handler, event: Event) -> None:
        await handler(event)
