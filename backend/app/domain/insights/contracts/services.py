"""Insights-domain service port."""

from typing import Protocol, runtime_checkable

from app.domain.insights.entities.insight import Insight


@runtime_checkable
class InsightEngine(Protocol):
    """Derives insights from the knowledge graph."""

    async def derive(self, subject_type: str, subject_id: int) -> list[Insight]: ...
    async def list_recent(self, limit: int = 20) -> list[Insight]: ...
