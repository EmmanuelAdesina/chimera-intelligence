"""Command: collect programs across all registered collectors."""

from typing import Any

from app.contracts.bus import EventBus
from app.contracts.collectors import CollectorRegistryPort
from app.domain.opportunity.contracts.events import ProgramCollectedEvent
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


async def run(
    collectors: CollectorRegistryPort,
    event_bus: EventBus,
    only: list[str] | None = None,
    **_: Any,
) -> dict[str, Any]:
    """Trigger a collection cycle, publishing one event per program."""
    names = only or collectors.list_collectors()
    total = 0
    for name in names:
        collector = collectors.build(name)
        programs = await collector.collect()
        for program in programs:
            await event_bus.publish(ProgramCollectedEvent(program=program))
            total += 1
    logger.info("command.collect_programs.complete", collectors=names, programs=total)
    return {"status": "success", "collectors": names, "programs": total}
