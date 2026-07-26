<<<<<<< HEAD
"""Program model."""

from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String, JSON
from sqlalchemy.orm import relationship

from backend.app.database.base import Base


class Program(Base):
    """Bug bounty program representation."""

    __tablename__ = "programs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    platform = Column(String, index=True, nullable=False)
    url = Column(String, nullable=True)
    status = Column(String, default="active", index=True)
    reward_min = Column(Float, default=0.0)
    reward_max = Column(Float, default=0.0)
    created_date = Column(DateTime, default=datetime.utcnow)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    automation_policy = Column(JSON, default=dict)

    scopes = relationship("Scope", back_populates="program", cascade="all, delete-orphan")
    company = relationship("CompanyIntelligence", back_populates="program", uselist=False, cascade="all, delete-orphan")
    ranking = relationship("Ranking", back_populates="program", uselist=False, cascade="all, delete-orphan")
    portfolio_entries = relationship("PortfolioEntry", back_populates="program", cascade="all, delete-orphan")
    snapshots = relationship("ProgramSnapshot", back_populates="program", cascade="all, delete-orphan")
=======
"""Program ORM model, including the automation_policy fields every downstream module reads.

Not yet implemented — lands in Milestone 2 (Collectors), alongside the HackerOne collector that first populates it.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
