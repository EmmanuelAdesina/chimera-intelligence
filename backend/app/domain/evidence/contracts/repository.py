"""Evidence persistence ports."""

from typing import Protocol, runtime_checkable

from app.domain.evidence.entities.evidence import Evidence


@runtime_checkable
class EvidenceRepository(Protocol):
    async def save_evidence(self, evidence: Evidence) -> Evidence: ...
    async def list_for_subject(self, subject_type: str, subject_id: int, limit: int = 50) -> list[Evidence]: ...
