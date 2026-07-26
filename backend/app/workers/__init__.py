<<<<<<< HEAD
"""Workers package."""

from backend.app.workers.collector_worker import CollectorWorker
from backend.app.workers.ranking_worker import RankingWorker
from backend.app.workers.notification_worker import NotificationWorker

__all__ = ["CollectorWorker", "RankingWorker", "NotificationWorker"]
=======
"""Background workers — collector, ranking, and notification workers.

Empty in Milestone 1. Implemented in Milestone 5 (Automation), which
is also where Celery and the scheduler get wired up.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
