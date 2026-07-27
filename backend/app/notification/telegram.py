"""Telegram notifier adapter."""

from typing import Any

import httpx

from app.contracts.notification import Notifier, NotificationMessage
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


class TelegramNotifier(Notifier):
    """Sends alerts via the Telegram Bot API."""

    channel_name = "telegram"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}
        self._token = self.config.get("bot_token")
        self._chat_id = self.config.get("chat_id")

    async def send(self, message: NotificationMessage) -> bool:
        if not self._token or not self._chat_id:
            logger.warning("telegram.not_configured")
            return False

        url = f"https://api.telegram.org/bot{self._token}/sendMessage"
        payload = {"chat_id": self._chat_id, "text": message.body, "parse_mode": "Markdown"}

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.post(url, json=payload)
                resp.raise_for_status()
            logger.info("telegram.sent", title=message.title)
            return True
        except Exception as exc:
            logger.error("telegram.failed", error=str(exc))
            return False
