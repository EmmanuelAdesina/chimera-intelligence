"""History domain."""
from app.history.interface import History
from app.history.impl import PersistenceBackedHistory
__all__ = ["History", "PersistenceBackedHistory"]
