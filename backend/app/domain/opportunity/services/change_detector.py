"""ChangeDetector domain service port + default implementation.

Emits opportunity-domain change events when scope snapshots differ.
"""

from typing import Protocol, runtime_checkable

from app.domain.opportunity.contracts.events import ChangeDetectedEvent
from app.domain.opportunity.entities.scope_asset import ScopeAsset


@runtime_checkable
class ChangeDetector(Protocol):
    """Detects changes between two scope snapshots."""

    def detect_scope_changes(
        self, program_id: int, old: list[ScopeAsset], new: list[ScopeAsset]
    ) -> list[ChangeDetectedEvent]: ...


class DefaultChangeDetector:
    """Compares scope snapshots and emits change events."""

    def detect_scope_changes(
        self, program_id: int, old: list[ScopeAsset], new: list[ScopeAsset]
    ) -> list[ChangeDetectedEvent]:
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
        for asset_type, value in removed:
            events.append(ChangeDetectedEvent(
                program_id=program_id,
                change_type="scope_removed",
                old_value={"asset_type": asset_type, "value": value},
                description=f"Asset removed: {value} ({asset_type})",
            ))
        return events
