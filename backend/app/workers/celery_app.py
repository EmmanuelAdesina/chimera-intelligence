"""Celery application reserved for independently deployable background workers."""

from celery import Celery

from backend.app.config.settings import get_settings

settings = get_settings()
celery_app = Celery("chimera", broker=str(settings.redis_url), backend=str(settings.redis_url))
celery_app.conf.update(
    task_always_eager=settings.celery_task_always_eager,
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)
