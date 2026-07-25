"""SQLAlchemy declarative base shared by all relational models."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class used by Chimera's future normalized database models."""
