"""Celery tasks.

Thin wrappers around domain operations.
"""

from app.platform.config.pydantic_config import get_config
from app.platform.logging.structlog_config import get_logger
from app.workers.celery_app import celery_app
from app.workers.handlers import Container

logger = get_logger(__name__)


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def run_collection(self) -> dict:
    """Trigger collection across all registered collectors."""
    import asyncio

    async def _run():
        config = get_config()
        container = Container(config)
        try:
            for name in container.collectors.list_collectors():
                collector = container.collectors.build(name)
                programs = await collector.collect()
                for prog in programs:
                    from app.platform.contracts.events import ProgramCollectedEvent
                    await container.event_bus.publish(ProgramCollectedEvent(program=prog))
            return {"status": "success", "collectors": container.collectors.list_collectors()}
        finally:
            await container.close()

    return asyncio.run(_run())


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def calculate_rankings(self) -> dict:
    """Recalculate rankings for all programs."""
    logger.info("task.calculate_rankings", task_id=self.request.id)
    return {"status": "scheduled", "task_id": self.request.id}


@celery_app.task(bind=True, max_retries=3, default_retry_delay=30)
def send_notifications(self, message_data: dict) -> dict:
    """Dispatch notifications."""
    logger.info("task.send_notifications", task_id=self.request.id)
    return {"status": "scheduled", "task_id": self.request.id}
