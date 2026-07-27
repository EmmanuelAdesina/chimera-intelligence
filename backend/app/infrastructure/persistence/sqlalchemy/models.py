"""SQLAlchemy ORM models — persistence mapping detail, never exposed outside persistence.

These map domain aggregates to relational tables. They contain NO business
rules — only column mapping. Each repository adapter translates between these
ORM rows and the domain entities.
"""

from sqlalchemy import JSON, Boolean, Float, ForeignKey, String, Text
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
    automation_policy: Mapped[dict] = mapped_column(JSON, default=dict)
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
    products: Mapped[list] = mapped_column(JSON, default=list)
    technologies: Mapped[list] = mapped_column(JSON, default=list)
    security_contact: Mapped[str | None] = mapped_column(String(255), nullable=True)
    security_page: Mapped[str | None] = mapped_column(String(512), nullable=True)
    disclosure_policy: Mapped[str | None] = mapped_column(Text, nullable=True)
    report_preferences: Mapped[dict] = mapped_column(JSON, default=dict)
    known_stack: Mapped[list] = mapped_column(JSON, default=list)

    programs: Mapped[list["ProgramORM"]] = relationship(back_populates="company")


class RankingORM(Base, AuditMixin):
    __tablename__ = "rankings"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    score: Mapped[float] = mapped_column(default=0.0, nullable=False, index=True)
    priority: Mapped[str | None] = mapped_column(String(20), nullable=True, index=True)
    reasoning: Mapped[list] = mapped_column(JSON, default=list)
    recommended_action: Mapped[str | None] = mapped_column(Text, nullable=True)
    factors: Mapped[dict] = mapped_column(JSON, default=dict)

    program: Mapped["ProgramORM"] = relationship(back_populates="ranking")


class PortfolioEntryORM(Base, AuditMixin):
    __tablename__ = "portfolio_entries"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id", ondelete="CASCADE"), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    priority: Mapped[float] = mapped_column(default=0.0, nullable=False, index=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)


class HistoryEntryORM(Base, AuditMixin):
    __tablename__ = "history_entries"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int | None] = mapped_column(ForeignKey("programs.id", ondelete="SET NULL"), nullable=True, index=True)
    company_id: Mapped[int | None] = mapped_column(ForeignKey("companies.id", ondelete="SET NULL"), nullable=True, index=True)
    action: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    details: Mapped[dict] = mapped_column(JSON, default=dict)


class EvidenceORM(Base, AuditMixin):
    __tablename__ = "evidence"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    subject_id: Mapped[int | None] = mapped_column(nullable=True, index=True)
    claim: Mapped[str] = mapped_column(Text, nullable=False)
    source: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    source_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    confidence: Mapped[float] = mapped_column(default=1.0, nullable=False)
    raw: Mapped[dict] = mapped_column(JSON, default=dict)


class KnowledgeFactORM(Base, AuditMixin):
    __tablename__ = "knowledge_facts"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    subject_id: Mapped[int | None] = mapped_column(nullable=True, index=True)
    predicate: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    obj: Mapped[str] = mapped_column(Text, nullable=False)
    evidence_ids: Mapped[list] = mapped_column(JSON, default=list)
    confidence: Mapped[float] = mapped_column(default=1.0, nullable=False)
    meta: Mapped[dict] = mapped_column("metadata", JSON, default=dict)


class KnowledgeEdgeORM(Base, AuditMixin):
    __tablename__ = "knowledge_edges"

    id: Mapped[int] = mapped_column(primary_key=True)
    from_subject_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    from_subject_id: Mapped[int] = mapped_column(nullable=False, index=True)
    to_subject_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    to_subject_id: Mapped[int] = mapped_column(nullable=False, index=True)
    relation: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    weight: Mapped[float] = mapped_column(default=1.0, nullable=False)
    evidence_ids: Mapped[list] = mapped_column(JSON, default=list)
    meta: Mapped[dict] = mapped_column("metadata", JSON, default=dict)


class CapabilityORM(Base, AuditMixin):
    __tablename__ = "capabilities"

    key: Mapped[str] = mapped_column(String(100), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    config: Mapped[dict] = mapped_column(JSON, default=dict)
