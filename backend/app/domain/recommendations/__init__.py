"""Recommendations domain — actionable advice derived from insights.

The terminal stage of the pipeline: knowledge -> insights -> recommendations.
Recommendations are what the operator actually acts on.
"""

from app.domain.recommendations.entities.recommendation import Recommendation

__all__ = ["Recommendation"]
