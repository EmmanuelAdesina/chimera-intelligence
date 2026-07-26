"""Tests for notification system."""

import pytest

from app.notification import default_registry
from app.platform.contracts.models import NotificationMessage


@pytest.mark.asyncio
async def test_telegram_not_configured() -> None:
    registry = default_registry()
    notifier = registry.build("telegram")
    msg = NotificationMessage(channel="telegram", title="Test", body="Hello")
    result = await notifier.send(msg)
    assert result is False  # No token configured


@pytest.mark.asyncio
async def test_discord_placeholder() -> None:
    registry = default_registry()
    notifier = registry.build("discord")
    msg = NotificationMessage(channel="discord", title="Test", body="Hello")
    result = await notifier.send(msg)
    assert result is True  # Placeholder always returns True
