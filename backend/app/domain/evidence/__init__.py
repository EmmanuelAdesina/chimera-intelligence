"""Evidence domain — raw, citable observations that feed knowledge.

Evidence is the immutable substrate: every claim that becomes knowledge must be
backed by at least one piece of evidence with a source and a timestamp.
"""

from app.domain.evidence.entities.evidence import Evidence

__all__ = ["Evidence"]
