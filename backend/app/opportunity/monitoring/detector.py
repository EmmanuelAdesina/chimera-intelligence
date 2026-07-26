"""Default change detector."""

from app.platform.contracts.events import ChangeDetectedEvent
from app.platform.contracts.models import ScopeAsset
from app.platform.logging.structlog_config import get_logger
from app.opportunity.monitoring.interface import ChangeDetector

logger = get_logger(__name__)


class DefaultChangeDetector:
    """Compares scope snapshots and emits change events."""

    def detect_scope_changes(self, program_id: int, old: list[ScopeAsset], new: list[ScopeAsset]) -> list[ChangeDetectedEvent]:
        old_set = {(s.asset_type, s.value) for s in old if s.in_scope}
        new_set = {(s.asset_type, s.value) for s in new if s.in_scope}

        added = new_set - old_set
        removed = old_set - new_set
        events: list[ChangeDetectedEvent] = []

        for asset_type, value in added:
            events.append(ChangeDetectedEvent(
                program_id=program_id,
                change_type="scope_added",
                new_value={"asset_type": asset_type, "value": value},
                description=f"New asset added: {value} ({asset_type})",
            ))
            logger.info("change.scope_added", program_id=program_id, asset=value)

        for asset_type, value in removed:
            events.append(ChangeDetectedEvent(
                program_id=program_id,
                change_type="scope_removed",
                old_value={"asset_type": asset_type, "value": value},
                description=f"Asset removed: {value} ({asset_type})",
            ))
            logger.info("change.scope_removed", program_id=program_id, asset=value)

        return events
