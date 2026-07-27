"""Default EvidenceRecorder implementation."""

from app.domain.evidence.contracts.repository import EvidenceRepository
from app.domain.evidence.contracts.services import EvidenceRecorder
from app.domain.evidence.entities.evidence import Evidence


class DefaultEvidenceRecorder(EvidenceRecorder):
    """Records evidence via the EvidenceRepository."""

    def __init__(self, repository: EvidenceRepository) -> None:
        self._repository = repository

    async def record(self, evidence: Evidence) -> Evidence:
        return await self._repository.save_evidence(evidence)

    async def for_subject(self, subject_type: str, subject_id: int, limit: int = 50) -> list[Evidence]:
        return await self._repository.list_for_subject(subject_type, subject_id, limit)
