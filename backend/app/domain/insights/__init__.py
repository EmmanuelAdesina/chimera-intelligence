"""Insights domain — derived, higher-order conclusions read from knowledge.

Insights are computed/derived facts: "Company X is shifting to API-first
products", "Technology Y correlates with higher payouts". They are produced by
reasoning engines that read the knowledge graph.
"""

from app.domain.insights.entities.insight import Insight

__all__ = ["Insight"]
