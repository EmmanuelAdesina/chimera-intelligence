"""Command: ingest a raw observation as citable evidence.

Every claim destined for knowledge enters here as evidence first, so the graph
is always traceable to a source.
"""

from typing import Any

from app.domain.evidence.contracts.services import EvidenceRecorder
from app.domain.evidence.entities.evidence import Evidence
from app.infrastructure.logging import get_logger

logger = get_logger(__name__)


async def run(recorder: EvidenceRecorder, evidence: Evidence, **_: Any) -> Evidence:
    saved = await recorder.record(evidence)
    logger.info("command.ingest_observation.complete", subject_type=saved.subject_type, source=saved.source)
    return saved
