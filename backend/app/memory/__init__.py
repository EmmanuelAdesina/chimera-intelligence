"""Deprecated compatibility namespace. Use app.history."""
from app.history import History, PersistenceBackedHistory
Memory = History
PersistenceBackedMemory = PersistenceBackedHistory
