"""Tests for the notification plugin family."""

import pytest

from app.contracts.notification import NotificationMessage
from app.notification import default_registry


@pytest.mark.asyncio
async def test_telegram_not_configured() -> None:
    notifier = default_registry().build("telegram")
    msg = NotificationMessage(channel="telegram", title="Test", body="Hello")
    assert await notifier.send(msg) is False  # no token configured


@pytest.mark.asyncio
async def test_discord_placeholder() -> None:
    notifier = default_registry().build("discord")
    msg = NotificationMessage(channel="discord", title="Test", body="Hello")
    assert await notifier.send(msg) is True  # placeholder always succeeds
