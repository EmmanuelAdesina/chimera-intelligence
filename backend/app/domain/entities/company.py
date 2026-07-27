"""Company intelligence entity."""
from typing import Any
from pydantic import BaseModel, Field

class Company(BaseModel):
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
