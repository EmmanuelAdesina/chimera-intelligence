"""Notification delivery value object."""
from typing import Any
from pydantic import BaseModel, Field
class NotificationMessage(BaseModel):
    channel: str
    title: str
    body: str
    metadata: dict[str, Any] = Field(default_factory=dict)
