"""Tests for event bus."""

import pytest

from app.platform.contracts.events import Event
from app.platform.events import LocalEventBus


@pytest.mark.asyncio
async def test_publish_no_handlers() -> None:
    bus = LocalEventBus()
    event = Event(event_type="test.noop")
    await bus.publish(event)  # Should not raise


@pytest.mark.asyncio
async def test_subscribe_and_publish() -> None:
    bus = LocalEventBus()
    received = []

    async def handler(event: Event) -> None:
        received.append(event.event_type)

    bus.subscribe("test.event", handler)
    await bus.publish(Event(event_type="test.event"))
    assert len(received) == 1
    assert received[0] == "test.event"


@pytest.mark.asyncio
async def test_handler_failure_isolated() -> None:
    bus = LocalEventBus()
    good_called = False

    async def bad_handler(event: Event) -> None:
        raise RuntimeError("boom")

    async def good_handler(event: Event) -> None:
        nonlocal good_called
        good_called = True

    bus.subscribe("test.fail", bad_handler)
    bus.subscribe("test.fail", good_handler)
    await bus.publish(Event(event_type="test.fail"))
    assert good_called is True
