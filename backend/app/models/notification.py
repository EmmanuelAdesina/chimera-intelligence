"""Notification log model."""

from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String, JSON, Boolean

from backend.app.database.base import Base


class NotificationLog(Base):
    """Log of alerts sent via Telegram, Discord, etc."""

    __tablename__ = "notification_logs"

    id = Column(Integer, primary_key=True, index=True)
    channel = Column(String, index=True, nullable=False)  # telegram, discord, email, whatsapp
    title = Column(String, nullable=False)
    message = Column(String, nullable=False)
    payload = Column(JSON, default=dict)
    sent_successfully = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
