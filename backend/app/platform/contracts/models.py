"""Domain contracts — stable, versioned, strongly typed.

Principle 12: Modules communicate only through versioned contracts.
Never by internal implementation.
"""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class Program(BaseModel):
    """Contract: Bug bounty program."""

    id: int | None = None
    name: str
    platform: str
    url: str
    status: str = "active"
    reward_min: float | None = None
    reward_max: float | None = None
    program_type: str | None = None
    rules: str | None = None
    automation_policy: dict[str, Any] = Field(default_factory=dict)
    company_id: int | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ScopeAsset(BaseModel):
    """Contract: Normalized scope asset."""

    id: int | None = None
    program_id: int
    asset_type: str  # domain, wildcard, mobile_app, api, cidr, url, cloud_asset, exclusion
    value: str
    in_scope: bool = True
    description: str | None = None


class Company(BaseModel):
    """Contract: Company intelligence profile."""

    id: int | None = None
    name: str
    industry: str | None = None
    products: list[str] = Field(default_factory=list)
    technologies: list[str] = Field(default_factory=list)
    security_contact: str | None = None
    security_page: str | None = None
    disclosure_policy: str | None = None
    report_preferences: dict[str, Any] = Field(default_factory=dict)
    known_stack: list[str] = Field(default_factory=list)


class RankingResult(BaseModel):
    """Contract: Opportunity ranking result."""

    program_id: int
    score: float
    priority: str
    reasoning: list[str] = Field(default_factory=list)
    recommended_action: str | None = None
    factors: dict[str, float] = Field(default_factory=dict)


class PortfolioEntry(BaseModel):
    """Contract: Portfolio entry."""

    id: int | None = None
    program_id: int
    status: str  # active_programs, watchlist, completed_programs
    priority: float = 0.0
    notes: str | None = None
    added_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ResearchHistoryEntry(BaseModel):
    """Contract: Research history log."""

    id: int | None = None
    program_id: int | None = None
    action: str
    details: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class NotificationMessage(BaseModel):
    """Contract: Notification payload."""

    channel: str
    title: str
    body: str
    metadata: dict[str, Any] = Field(default_factory=dict)
