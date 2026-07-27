"""Celery application.

Principle 14: Design for distributed execution.
"""

from celery import Celery

from app.infrastructure.config.pydantic_config import get_config
from app.infrastructure.logging.structlog_config import get_logger

config = get_config()
logger = get_logger(__name__)

celery_app = Celery(
    "chimera",
    broker=config.celery_broker_url,
    backend=config.celery_result_backend,
    include=["app.workers.tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600,
    task_soft_time_limit=3300,
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=1000,
    result_expires=3600 * 24 * 7,
    broker_connection_retry_on_startup=True,
    task_default_queue="default",
    task_routes={
        "app.workers.tasks.run_collection": {"queue": "collectors"},
        "app.workers.tasks.calculate_rankings": {"queue": "ranking"},
        "app.workers.tasks.send_notifications": {"queue": "notifications"},
    },
)

logger.info("celery.configured", broker=config.celery_broker_url)
