"""Workers — Celery background tasks + worker-local capability cache sync."""

from app.infrastructure.messaging.celery_app import celery_app

__all__ = ["celery_app"]
