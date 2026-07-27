"""Tests for the kernel command/query dispatcher."""

import pytest

from app.kernel.dispatcher import Dispatcher


@pytest.mark.asyncio
async def test_register_and_dispatch() -> None:
    bus = Dispatcher()

    async def echo(value: str) -> str:
        return value.upper()

    bus.register("echo", echo)
    assert bus.has("echo")
    assert await bus.dispatch("echo", value="hi") == "HI"


@pytest.mark.asyncio
async def test_unknown_handler_raises() -> None:
    bus = Dispatcher()
    try:
        await bus.dispatch("nope")
    except KeyError:
        pass
    else:
        raise AssertionError("expected KeyError for unknown handler")
