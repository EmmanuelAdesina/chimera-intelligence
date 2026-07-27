"""Change detector interface."""

from typing import Protocol

from app.domain.events import ChangeDetectedEvent
from app.domain.entities import ScopeAsset


class ChangeDetector(Protocol):
    """Detects changes between program snapshots."""

    def detect_scope_changes(self, program_id: int, old: list[ScopeAsset], new: list[ScopeAsset]) -> list[ChangeDetectedEvent]: ...
