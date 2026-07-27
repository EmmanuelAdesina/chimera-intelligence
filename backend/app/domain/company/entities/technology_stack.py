"""TechnologyStack entity — observed/detected technologies for a company."""

from pydantic import BaseModel, Field


class TechnologyStack(BaseModel):
    """The detected technology stack of a company."""

    id: int | None = None
    company_id: int
    components: list[str] = Field(default_factory=list)
    cloud_providers: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
    confidence: float = 0.0
