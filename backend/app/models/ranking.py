<<<<<<< HEAD
"""Ranking and Opportunity Score model."""

from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship

from backend.app.database.base import Base


class Ranking(Base):
    """Opportunity ranking and scoring breakdown."""

    __tablename__ = "rankings"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    score = Column(Float, index=True, nullable=False)
    reasons = Column(JSON, default=list)
    factors = Column(JSON, default=dict)
    calculated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    program = relationship("Program", back_populates="ranking")
=======
"""Opportunity score ORM model.

Not yet implemented — lands in Milestone 4 (Leverage).
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
