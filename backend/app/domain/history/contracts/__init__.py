"""History-domain contracts."""

from app.domain.history.contracts.services import History
from app.domain.history.contracts.repository import HistoryRepository

__all__ = ["History", "HistoryRepository"]
