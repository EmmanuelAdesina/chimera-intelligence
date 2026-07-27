"""Handler: program.collected -> normalize scope -> rank -> maybe flag high."""

from typing import Any

from app.contracts.bus import EventBus, Handler
from app.contracts.events import Event
from app.domain.opportunity.contracts.events import (
    HighOpportunityDetectedEvent,
    ProgramCollectedEvent,
    RankingCalculatedEvent,
    ScopeNormalizedEvent,
)
from app.domain.opportunity.entities.scope_asset import ScopeAsset
from app.domain.opportunity.services.ranking.ranker import Ranker
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


def make_handler(container: Any) -> Handler:
    event_bus: EventBus = container.event_bus
    ranker: Ranker = container.ranker

    async def handler(event: Event) -> None:
        if not isinstance(event, ProgramCollectedEvent):
            return
        prog = event.program
        logger.info("handler.program_collected", program=prog.name, trace_id=event.trace.trace_id)

        scopes = [
            ScopeAsset(
                program_id=prog.id or 0,
                asset_type="domain",
                value=f"*.{prog.name.lower().replace(' ', '')}.com",
                in_scope=True,
            )
        ]
        await event_bus.publish(ScopeNormalizedEvent(
            trace=event.trace, program_id=prog.id or 0, scopes=scopes
        ))

        ranking = await ranker.rank(prog, scopes)
        await event_bus.publish(RankingCalculatedEvent(
            trace=event.trace, program_id=prog.id or 0, ranking=ranking
        ))

        if ranking.is_high:
            await event_bus.publish(HighOpportunityDetectedEvent(
                trace=event.trace,
                program_id=prog.id or 0,
                score=ranking.score,
                reasons=ranking.reasoning,
            ))

    return handler
