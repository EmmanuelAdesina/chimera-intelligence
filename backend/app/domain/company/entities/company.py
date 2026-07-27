"""Company entity — the intelligence profile for a single organization."""

from typing import Any

from pydantic import BaseModel, Field


class Company(BaseModel):
    """A company intelligence profile.

    Aggregates products, technology, and disclosure posture. Enriched over time
    and contributes facts to the knowledge graph.
    """

    id: int | None = None
    name: str
    industry: str | None = None
    products: list[Any] = Field(default_factory=list)
    technologies: list[str] = Field(default_factory=list)
    security_contact: str | None = None
    security_page: str | None = None
    disclosure_policy: str | None = None
    report_preferences: dict[str, Any] = Field(default_factory=dict)
    known_stack: list[str] = Field(default_factory=list)
