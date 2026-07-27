"""In-memory event bus implementation.

V1: Local async event bus.
V2: Swap to RedisEventBus via config — no code changes.
"""

import asyncio
from typing import Callable, Coroutine

from app.domain.events import Event
from app.infrastructure.events.interface import EventBus, Handler
from app.infrastructure.logging.structlog_config import get_logger

logger = get_logger(__name__)


class LocalEventBus:
    """Async in-memory event bus for single-node deployments."""

    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = {}

    def subscribe(self, event_type: str, handler: Handler) -> None:
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        self._handlers[event_type].append(handler)
        logger.debug("event_bus.subscribe", event_type=event_type, handler=handler.__name__)

    def unsubscribe(self, event_type: str, handler: Handler) -> None:
        if event_type in self._handlers:
            self._handlers[event_type] = [
                h for h in self._handlers[event_type] if h != handler
            ]

    async def publish(self, event: Event) -> None:
        handlers = self._handlers.get(event.event_type, [])
        if not handlers:
            logger.debug("event_bus.no_handlers", event_type=event.event_type, event_id=event.event_id)
            return

        logger.info(
            "event_bus.publish",
            event_type=event.event_type,
            event_id=event.event_id,
            trace_id=event.trace_id,
            handler_count=len(handlers),
        )

        # Run handlers concurrently, isolated failures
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
