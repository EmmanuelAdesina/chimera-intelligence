"""History domain — immutable facts recorded over time.

Renamed from the legacy `memory/` package. History is the append-only record of
what happened (changes detected, research performed, observations ingested).
This is distinct from *memory* (AI runtime memory), which may be introduced
later as its own concern.
"""

from app.domain.history.entities.history_entry import HistoryEntry

__all__ = ["HistoryEntry"]
