"""Historical tracking and program change snapshots."""

from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship

from backend.app.database.base import Base


class ProgramSnapshot(Base):
    """Snapshot of program state and scope for change detection."""

    __tablename__ = "program_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, index=True)
    snapshot_date = Column(DateTime, default=datetime.utcnow)
    data = Column(JSON, default=dict)
    change_log = Column(JSON, default=list)

    program = relationship("Program", back_populates="snapshots")
