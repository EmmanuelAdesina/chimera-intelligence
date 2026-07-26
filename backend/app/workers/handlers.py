"""Event handlers.

Principle 4: Modules communicate via events, not direct calls.
Each handler is a closure capturing the container.
"""

from typing import Any

from app.platform.contracts.events import (
    ChangeDetectedEvent,
    Event,
    HighOpportunityDetectedEvent,
    NotificationRequestedEvent,
    ProgramCollectedEvent,
    RankingCalculatedEvent,
    ScopeNormalizedEvent,
)
from app.platform.contracts.models import NotificationMessage, ScopeAsset
from app.platform.logging.structlog_config import get_logger

logger = get_logger(__name__)


def on_program_collected(container: Any):
    """Handle program.collected: parse scope, detect changes, rank."""
    async def handler(event: Event) -> None:
        if not isinstance(event, ProgramCollectedEvent):
            return
        prog = event.program
        logger.info("handler.program_collected", program=prog.name, trace_id=event.trace_id)

        # Parse scope (mock scopes for V1)
        scopes = [ScopeAsset(
            program_id=prog.id or 0,
            asset_type="domain",
            value=f"*.{prog.name.lower().replace(' ', '')}.com",
            in_scope=True,
        )]

        # Publish scope normalized
        await container.event_bus.publish(ScopeNormalizedEvent(
            trace_id=event.trace_id,
            program_id=prog.id or 0,
            scopes=scopes,
        ))

        # Rank
        ranking = await container.ranker.rank(prog, scopes)
        await container.event_bus.publish(RankingCalculatedEvent(
            trace_id=event.trace_id,
            program_id=prog.id or 0,
            ranking=ranking,
        ))

        # High opportunity check
        if ranking.score >= 70:
            await container.event_bus.publish(HighOpportunityDetectedEvent(
                trace_id=event.trace_id,
                program_id=prog.id or 0,
                score=ranking.score,
                reasons=ranking.reasoning,
            ))

    return handler


def on_change_detected(container: Any):
    """Handle change.detected: record to memory."""
    async def handler(event: Event) -> None:
        if not isinstance(event, ChangeDetectedEvent):
            return
        await container.memory.record_change(event)
        logger.info("handler.change_detected", program_id=event.program_id, change_type=event.change_type)
    return handler


def on_high_opportunity(container: Any):
    """Handle opportunity.high: dispatch notification."""
    async def handler(event: Event) -> None:
        if not isinstance(event, HighOpportunityDetectedEvent):
            return
        notifier = container.notifiers.build(container.config.notifier_provider, {
            "bot_token": container.config.telegram_bot_token,
            "chat_id": container.config.telegram_chat_id,
        })
        msg = NotificationMessage(
            channel=notifier.channel_name,
            title=f"High Opportunity: Score {event.score}",
            body=f"Program ID {event.program_id} scored {event.score}/100. Reasons: {', '.join(event.reasons)}",
        )
        await notifier.send(msg)
        logger.info("handler.high_opportunity", program_id=event.program_id, score=event.score)
    return handler
