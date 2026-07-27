"""Evidence-domain service port."""

from typing import Protocol, runtime_checkable

from app.domain.evidence.entities.evidence import Evidence


@runtime_checkable
class EvidenceRecorder(Protocol):
    """Records evidence so it can later be promoted into knowledge."""

    async def record(self, evidence: Evidence) -> Evidence: ...
    async def for_subject(self, subject_type: str, subject_id: int, limit: int = 50) -> list[Evidence]: ...
