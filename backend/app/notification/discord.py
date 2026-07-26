"""Discord notifier stub."""

from typing import Any

from app.notification.interface import Notifier
from app.platform.contracts.models import NotificationMessage
from app.platform.logging.structlog_config import get_logger

logger = get_logger(__name__)


class DiscordNotifier:
    """Placeholder for Discord webhook integration."""

    channel_name = "discord"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}

    async def send(self, message: NotificationMessage) -> bool:
        logger.info("discord.sent_placeholder", title=message.title)
        return True
