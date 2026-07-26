<<<<<<< HEAD
"""Company Intelligence model."""

from sqlalchemy import Column, ForeignKey, Integer, String, JSON
from sqlalchemy.orm import relationship

from backend.app.database.base import Base


class CompanyIntelligence(Base):
    """Company context profile for bounty programs."""

    __tablename__ = "company_intelligence"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    name = Column(String, index=True, nullable=False)
    industry = Column(String, index=True, nullable=True)
    products = Column(JSON, default=list)
    technologies = Column(JSON, default=list)
    security_contact = Column(String, nullable=True)
    report_preferences = Column(JSON, default=dict)

    program = relationship("Program", back_populates="company")
=======
"""Company ORM model.

Not yet implemented — lands in Milestone 3 (Intelligence), when Company Intelligence needs persistent storage.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
