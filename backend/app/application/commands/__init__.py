"""Write-side use cases — one file per command."""

from app.application.commands.collect_programs import run as collect_programs
from app.application.commands.detect_scope_changes import run as detect_scope_changes
from app.application.commands.enrich_company import run as enrich_company
from app.application.commands.ingest_observation import run as ingest_observation
from app.application.commands.record_evidence import run as record_evidence
from app.application.commands.publish_knowledge import run as publish_knowledge

__all__ = [
    "collect_programs",
    "detect_scope_changes",
    "enrich_company",
    "ingest_observation",
    "record_evidence",
    "publish_knowledge",
]
