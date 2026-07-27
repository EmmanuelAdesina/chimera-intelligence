"""Evidence-domain contracts."""

from app.domain.evidence.contracts.services import EvidenceRecorder
from app.domain.evidence.contracts.repository import EvidenceRepository

__all__ = ["EvidenceRecorder", "EvidenceRepository"]
