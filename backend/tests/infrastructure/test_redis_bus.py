"""Tests for the Redis-backed event bus (serialization + selection).

These exercise typed (de)serialization, local dispatch, and provider selection
without a live broker; the Redis client is lazy and does not connect on
construction.
"""

import pytest

from app.contracts.capabilities import CapabilitySnapshot
from app.domain.capabilities.contracts.events import CapabilityChangedEvent
from app.domain.opportunity.contracts.events import (
    HighOpportunityDetectedEvent,
    ProgramCollectedEvent,
)
from app.domain.opportunity.entities.program import Program
from app.infrastructure.config.pydantic_config import PydanticConfig
from app.infrastructure.events import RedisEventBus


def _bus() -> RedisEventBus:
    return RedisEventBus(PydanticConfig(
        environment="testing",
        secret_key="x" * 32,
        database_url="sqlite+aiosqlite:///:memory:",
        redis_url="redis://localhost:0/1",
    ))


def test_encode_decode_roundtrip_preserves_typed_event() -> None:
    event = ProgramCollectedEvent(program=Program(name="X", platform="h1", url="u"))
    decoded = RedisEventBus.decode(RedisEventBus.encode(event))
    assert isinstance(decoded, ProgramCollectedEvent)
    assert decoded.program.name == "X"
    assert decoded.event_type == "program.collected"


def test_decode_roundtrip_for_capability_event() -> None:
    event = CapabilityChangedEvent(snapshot=CapabilitySnapshot(capabilities={"a": True}))
    decoded = RedisEventBus.decode(RedisEventBus.encode(event))
    assert isinstance(decoded, CapabilityChangedEvent)
    assert decoded.snapshot.is_active("a") is True


def test_decode_unknown_type_returns_none() -> None:
    assert RedisEventBus.decode('{"event_type": "totally.unknown", "payload": {}}') is None


@pytest.mark.asyncio
async def test_redis_bus_dispatches_local_handlers() -> None:
    bus = _bus()
    received: list[float] = []

    async def handler(e: HighOpportunityDetectedEvent) -> None:
        received.append(e.score)

    bus.subscribe("opportunity.high", handler)
    await bus._dispatch(HighOpportunityDetectedEvent(program_id=1, score=80.0))
    assert received == [80.0]
    await bus.close()


def test_container_selects_redis_bus_when_configured() -> None:
    from app.kernel.container import Container

    config = PydanticConfig(
        environment="testing",
        secret_key="x" * 32,
        database_url="sqlite+aiosqlite:///:memory:",
        redis_url="redis://localhost:0/1",
        cache_provider="memory",
        event_bus_provider="redis",
    )
    c = Container(config)
    assert isinstance(c.event_bus, RedisEventBus)
