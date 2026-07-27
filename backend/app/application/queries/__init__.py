"""Read-side use cases — one file per query."""

from app.application.queries.get_program import run as get_program
from app.application.queries.search_company import run as search_company
from app.application.queries.get_knowledge import run as get_knowledge
from app.application.queries.list_history import run as list_history
from app.application.queries.list_recommendations import run as list_recommendations

__all__ = [
    "get_program",
    "search_company",
    "get_knowledge",
    "list_history",
    "list_recommendations",
]
