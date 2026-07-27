"""Distributed event bus backed by Redis Pub/Sub.

Implements the same global `EventBus` port as `LocalEventBus`, so switching from
single-node to multi-node is a config change (`event_bus_provider=redis`) with no
other layer affected.

Behaviour:
  * `publish()` dispatches to local handlers AND broadcasts a typed payload to a
    Redis channel so other nodes receive it.
  * `listen()` is a long-running coroutine run as a background task on each API
    node / worker. It subscribes to Redis Pub/Sub, reconstructs the typed event
    via the event-type registry, and dispatches locally — fanning events out
    across thousands of workers with no single-node coupling.

Construction is connection-free (Redis is lazy), so selecting the provider does
not require a reachable broker.
"""

import asyncio

import redis.asyncio as aioredis

from app.contracts.bus import EventBus, Handler
from app.contracts.event_registry import event_class_for
from app.contracts.events import Event
from app.infrastructure.config.interface import Config
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class RedisEventBus(EventBus):
    """Multi-node event bus over Redis Pub/Sub."""

    def __init__(self, config: Config, channel_prefix: str = "chimera.events") -> None:
        self._client = aioredis.from_url(config.redis_url, encoding="utf-8", decode_responses=True)
        self._prefix = channel_prefix
        self._handlers: dict[str, list[Handler]] = {}
        self._listener: asyncio.Task[None] | None = None
        logger.info("event_bus.redis.configured", url=config.redis_url)

    # -- EventBus port --
    def subscribe(self, event_type: str, handler: Handler) -> None:
        self._handlers.setdefault(event_type, []).append(handler)
        logger.debug("event_bus.redis.subscribe", event_type=event_type)

    def unsubscribe(self, event_type: str, handler: Handler) -> None:
        if event_type in self._handlers:
            self._handlers[event_type] = [h for h in self._handlers[event_type] if h != handler]

    async def publish(self, event: Event) -> None:
        # 1) local dispatch (same-node subscribers)
        await self._dispatch(event)
        # 2) broadcast to other nodes
        try:
            await self._client.publish(self._channel(event.event_type), self.encode(event))
        except Exception as exc:  # pragma: no cover - requires live broker
            logger.error("event_bus.redis.publish_failed", event_type=event.event_type, error=str(exc))

    # -- distributed listener --
    async def listen(self) -> None:
        """Background task: receive remote publishes and dispatch locally."""
        pubsub = self._client.pubsub()
        await pubsub.psubscribe(f"{self._prefix}:*")
        logger.info("event_bus.redis.listening")
        try:
            async for message in pubsub.listen():
                if message.get("type") != "message":
                    continue
                event = self.decode(message["data"])
                if event is not None:
                    await self._dispatch(event)
        finally:
            await pubsub.aclose()  # type: ignore[attr-defined]

    def start_listener(self) -> asyncio.Task[None]:
        """Start the background listener task (call once per node)."""
        if self._listener is None or self._listener.done():
            self._listener = asyncio.create_task(self.listen())
        return self._listener

    async def close(self) -> None:
        if self._listener is not None:
            self._listener.cancel()
        await self._client.aclose()  # type: ignore[attr-defined]
        logger.info("event_bus.redis.closed")

    # -- (de)serialization --
    @staticmethod
    def encode(event: Event) -> str:
        return event.model_dump_json()

    @staticmethod
    def decode(raw: str) -> Event | None:
        import json

        probe = json.loads(raw)
        cls = event_class_for(probe.get("event_type", ""))
        if cls is None:
            logger.warning("event_bus.redis.unknown_type", event_type=probe.get("event_type"))
            return None
        return cls.model_validate_json(raw)

    # -- internals --
    def _channel(self, event_type: str) -> str:
        return f"{self._prefix}:{event_type}"

    async def _dispatch(self, event: Event) -> None:
        for handler in self._handlers.get(event.event_type, []):
            try:
                await handler(event)
            except Exception as exc:
                logger.error(
                    "event_bus.handler_failed",
                    event_type=event.event_type,
                    handler=getattr(handler, "__name__", "handler"),
                    error=str(exc),
                )
