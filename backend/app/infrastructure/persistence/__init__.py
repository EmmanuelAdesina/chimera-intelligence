"""Persistence package."""
from app.infrastructure.persistence.interface import Persistence
from app.infrastructure.persistence.sqlalchemy import SQLAlchemyPersistence
__all__ = ["Persistence", "SQLAlchemyPersistence"]
