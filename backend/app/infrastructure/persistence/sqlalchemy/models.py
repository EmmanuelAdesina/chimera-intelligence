"""SQLAlchemy ORM models — implementation detail, never exposed outside persistence layer."""

from sqlalchemy import JSON, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.sqlalchemy.base import AuditMixin, Base


class ProgramORM(Base, AuditMixin):
    __tablename__ = "programs"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    platform: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    url: Mapped[str] = mapped_column(String(512), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="active", index=True)
    reward_min: Mapped[float | None] = mapped_column(Float, nullable=True)
    reward_max: Mapped[float | None] = mapped_column(Float, nullable=True)
    program_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    rules: Mapped[str | None] = mapped_column(Text, nullable=True)
    automation_policy: Mapped[dict] = mapped_column(JSON, default_factory=dict)
    company_id: Mapped[int | None] = mapped_column(ForeignKey("companies.id"), nullable=True)

    scopes: Mapped[list["ScopeORM"]] = relationship(back_populates="program", cascade="all, delete-orphan")
    company: Mapped["CompanyORM | None"] = relationship(back_populates="programs")
    ranking: Mapped["RankingORM | None"] = relationship(back_populates="program", cascade="all, delete-orphan")


class ScopeORM(Base, AuditMixin):
    __tablename__ = "scopes"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, index=True)
    asset_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    value: Mapped[str] = mapped_column(String(512), nullable=False)
    in_scope: Mapped[bool] = mapped_column(default=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    program: Mapped["ProgramORM"] = relationship(back_populates="scopes")


class CompanyORM(Base, AuditMixin):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    industry: Mapped[str | None] = mapped_column(String(100), nullable=True)
    products: Mapped[list] = mapped_column(JSON, default_factory=list)
    technologies: Mapped[list] = mapped_column(JSON, default_factory=list)
    security_contact: Mapped[str | None] = mapped_column(String(255), nullable=True)
    security_page: Mapped[str | None] = mapped_column(String(512), nullable=True)
    disclosure_policy: Mapped[str | None] = mapped_column(Text, nullable=True)
    report_preferences: Mapped[dict] = mapped_column(JSON, default_factory=dict)
    known_stack: Mapped[list] = mapped_column(JSON, default_factory=list)

    programs: Mapped[list["ProgramORM"]] = relationship(back_populates="company")


class RankingORM(Base, AuditMixin):
    __tablename__ = "rankings"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    score: Mapped[float] = mapped_column(default=0.0, nullable=False, index=True)
    priority: Mapped[str | None] = mapped_column(String(20), nullable=True, index=True)
    reasoning: Mapped[list] = mapped_column(JSON, default_factory=list)
    recommended_action: Mapped[str | None] = mapped_column(Text, nullable=True)
    factors: Mapped[dict] = mapped_column(JSON, default_factory=dict)

    program: Mapped["ProgramORM"] = relationship(back_populates="ranking")


class PortfolioEntryORM(Base, AuditMixin):
    __tablename__ = "portfolio_entries"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    priority: Mapped[float] = mapped_column(default=0.0, nullable=False, index=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)


class ResearchHistoryORM(Base, AuditMixin):
    __tablename__ = "research_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int | None] = mapped_column(ForeignKey("programs.id", ondelete="SET NULL"), nullable=True, index=True)
    action: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    details: Mapped[dict] = mapped_column(JSON, default_factory=dict)
