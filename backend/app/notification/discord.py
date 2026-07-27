"""Discord notifier stub adapter."""

from typing import Any

from app.contracts.notification import Notifier, NotificationMessage
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class DiscordNotifier(Notifier):
    """Placeholder for a Discord webhook integration."""

    channel_name = "discord"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def send(self, message: NotificationMessage) -> bool:
        logger.info("discord.sent_placeholder", title=message.title)
        return True
