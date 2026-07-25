"""Portfolio Manager models."""

from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text, JSON
from sqlalchemy.orm import relationship

from backend.app.database.base import Base


class PortfolioEntry(Base):
    """Portfolio state for active programs, watchlist, or completed programs."""

    __tablename__ = "portfolio_entries"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(String, index=True, nullable=False)  # active_programs, watchlist, completed_programs
    priority = Column(Float, default=0.0, index=True)
    notes = Column(Text, nullable=True)
    added_at = Column(DateTime, default=datetime.utcnow)

    program = relationship("Program", back_populates="portfolio_entries")


class ResearchHistoryEntry(Base):
    """Research history tracking."""

    __tablename__ = "research_history"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"), nullable=True, index=True)
    action = Column(String, index=True, nullable=False)
    details = Column(JSON, default=dict)
    timestamp = Column(DateTime, default=datetime.utcnow)
