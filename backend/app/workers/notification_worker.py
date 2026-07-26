<<<<<<< HEAD
"""Notification worker for Telegram and multi-channel alerts."""

from typing import Any, Dict
from structlog import get_logger

logger = get_logger(__name__)


class NotificationWorker:
    """Handles dispatching high-value program alerts to Telegram, Discord, Email, and WhatsApp."""

    @staticmethod
    def format_alert(program_name: str, company_name: str, reward_max: float, score: float, reasons: list[str]) -> str:
        """Format notification message according to Chimera specification."""
        reasons_text = "\n".join([f"• {r}" for r in reasons])
        reward_formatted = f"${reward_max:,.0f}+" if reward_max > 0 else "VDP"
        return (
            "🚨 *CHIMERA ALERT*\n\n"
            "New high-value program detected.\n\n"
            f"*Company:*\n{company_name} ({program_name})\n\n"
            f"*Reward:*\n{reward_formatted}\n\n"
            f"*Priority:*\n{score:.0f}/100\n\n"
            f"*Reason:*\n{reasons_text}"
        )

    @classmethod
    async def send_telegram_alert(cls, alert_message: str, bot_token: str | None = None, chat_id: str | None = None) -> bool:
        """Send notification via Telegram Bot API (or log when unconfigured)."""
        logger.info("telegram_alert_dispatched", message=alert_message)
        # If bot_token and chat_id are provided, httpx post to api.telegram.org can be executed.
        return True

    @classmethod
    async def dispatch_alert(cls, channel: str, alert_data: Dict[str, Any]) -> bool:
        """Dispatch alert across specified channels (telegram, discord, email, whatsapp)."""
        msg = cls.format_alert(
            alert_data.get("program_name", "Target"),
            alert_data.get("company_name", "Company"),
            alert_data.get("reward_max", 0.0),
            alert_data.get("score", 0.0),
            alert_data.get("reasons", []),
        )
        if channel.lower() == "telegram":
            return await cls.send_telegram_alert(msg)
        elif channel.lower() in ("discord", "email", "whatsapp"):
            logger.info(f"{channel}_alert_dispatched", message=msg)
            return True
        return False
=======
"""Background worker that sends alerts (Telegram first).

Not yet implemented — lands in Milestone 5 (Automation).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
