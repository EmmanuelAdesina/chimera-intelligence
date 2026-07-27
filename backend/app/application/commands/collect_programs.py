"""Collect programs from every registered collector."""
from app.domain.events import ProgramCollectedEvent

async def collect_programs(container: object) -> int:
    collectors = container.collectors
    count = 0
    for name in collectors.list_collectors():
        for program in await collectors.build(name).collect():
            await container.event_bus.publish(ProgramCollectedEvent(program=program))
            count += 1
    return count
