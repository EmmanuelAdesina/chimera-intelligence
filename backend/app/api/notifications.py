"""Notification API endpoints."""

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Any, Dict

from backend.app.database.session import get_database_session_from_request
from backend.app.workers.notification_worker import NotificationWorker
from backend.app.models.notification import NotificationLog

router = APIRouter(prefix="/notifications", tags=["notifications"])


class AlertRequest(BaseModel):
    channel: str = "telegram"  # telegram, discord, email, whatsapp
    program_name: str
    company_name: str
    reward_max: float
    score: float
    reasons: list[str]


@router.post("/send", summary="Dispatch high-value alert via Telegram or other channels")
async def send_alert(
    body: AlertRequest,
    session: AsyncSession = Depends(get_database_session_from_request),
) -> dict:
    """Send alert via Telegram Bot or configured channel."""
    success = await NotificationWorker.dispatch_alert(body.channel, body.dict())

    log_entry = NotificationLog(
        channel=body.channel,
        title=f"High-value target: {body.company_name}",
        message=NotificationWorker.format_alert(body.program_name, body.company_name, body.reward_max, body.score, body.reasons),
        payload=body.dict(),
        sent_successfully=success,
    )
    session.add(log_entry)
    await session.commit()

    return {"status": "success", "dispatched": success}
