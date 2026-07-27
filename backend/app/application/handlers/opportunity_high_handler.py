"""Handler: opportunity.high -> dispatch a notification.

Depends only on global notification contracts (NotificationMessage,
NotifierRegistryPort) — never on the `notification` package itself — so the
notification implementation can be swapped without touching this handler.
"""

from typing import Any

from app.contracts.bus import Handler
from app.contracts.events import Event
from app.contracts.notification import NotificationMessage, NotifierRegistryPort
from app.domain.opportunity.contracts.events import HighOpportunityDetectedEvent
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


def make_handler(container: Any) -> Handler:
    notifiers: NotifierRegistryPort = container.notifiers

    async def handler(event: Event) -> None:
        if not isinstance(event, HighOpportunityDetectedEvent):
            return
        notifier = notifiers.build(container.config.notifier_provider, {
            "bot_token": container.config.telegram_bot_token,
            "chat_id": container.config.telegram_chat_id,
        })
        msg = NotificationMessage(
            channel=notifier.channel_name,
            title=f"High Opportunity: Score {event.score}",
            body=f"Program ID {event.program_id} scored {event.score}/100. "
                 f"Reasons: {', '.join(event.reasons)}",
        )
        await notifier.send(msg)
        logger.info("handler.high_opportunity", program_id=event.program_id, score=event.score)

    return handler
