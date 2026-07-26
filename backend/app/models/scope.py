<<<<<<< HEAD
"""Scope model for normalized target assets."""

from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from backend.app.database.base import Base


class Scope(Base):
    """Normalized target scope asset."""

    __tablename__ = "scopes"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, index=True)
    asset_type = Column(String, index=True, nullable=False)  # domain, mobile_app, api, ip_range, exclusion
    value = Column(String, index=True, nullable=False)
    in_scope = Column(Boolean, default=True, index=True)

    program = relationship("Program", back_populates="scopes")
=======
"""Scope ORM model (normalized asset records: domains, wildcards, mobile apps, APIs, CIDRs, exclusions, ...).

Not yet implemented — lands in Milestone 2 (Collectors), alongside the scope parser.
"""
>>>>>>> 7eee1ec (feat: updated all codebase)
