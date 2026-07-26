"""Persistence package."""
from app.platform.persistence.interface import Persistence
from app.platform.persistence.sqlalchemy import SQLAlchemyPersistence
__all__ = ["Persistence", "SQLAlchemyPersistence"]
