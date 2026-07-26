"""Scope parser interface."""

from typing import Protocol

from app.platform.contracts.models import ScopeAsset


class ScopeParser(Protocol):
    """Normalizes platform-specific scope into internal representation."""

    def parse(self, raw_scopes: list[dict], program_id: int) -> list[ScopeAsset]: ...
