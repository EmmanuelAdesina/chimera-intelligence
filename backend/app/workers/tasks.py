"""Celery tasks — thin wrappers around application commands/queries.

Workers build their own container (composition root) per task, run a command,
and tear down. No business logic lives here.
"""

from app.application.commands import collect_programs
from app.infrastructure.config.pydantic_config import get_config
from app.infrastructure.logging import get_logger
from app.infrastructure.messaging.celery_app import celery_app
from app.kernel.container import Container

logger = get_logger(__name__)


def _build_container() -> Container:
    return Container(get_config())


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def run_collection(self) -> dict:
    """Trigger collection across all registered collectors."""
    import asyncio

    async def _run() -> dict:
        container = _build_container()
        await container.startup()
        try:
            return await collect_programs(
                collectors=container.collectors,
                event_bus=container.event_bus,
            )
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
