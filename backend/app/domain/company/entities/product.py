"""Product entity — a single product/service offered by a company."""

from typing import Any

from pydantic import BaseModel, Field


class Product(BaseModel):
    """A distinct product or service of a company."""

    id: int | None = None
    company_id: int
    name: str
    category: str | None = None
    url: str | None = None
    technologies: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
