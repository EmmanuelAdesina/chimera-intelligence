"""DisclosurePolicy entity — how a company accepts vulnerability reports."""

from typing import Any

from pydantic import BaseModel, Field


class DisclosurePolicy(BaseModel):
    """A company's coordinated-disclosure posture."""

    id: int | None = None
    company_id: int
    safe_harbor: bool = False
    communication_channel: str | None = None
    pgp_key: str | None = None
    response_sla_hours: int | None = None
    rewards_monetary: bool = False
    terms: dict[str, Any] = Field(default_factory=dict)
