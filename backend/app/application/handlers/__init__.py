"""Event handlers — one per file. Each is a factory returning an async handler."""

from app.application.handlers.collect_programs_handler import make_handler as make_collect_programs_handler
from app.application.handlers.detect_scope_changes_handler import make_handler as make_detect_scope_changes_handler
from app.application.handlers.opportunity_high_handler import make_handler as make_opportunity_high_handler
from app.application.handlers.capability_changed_handler import make_local_cache_refresher

__all__ = [
    "make_collect_programs_handler",
    "make_detect_scope_changes_handler",
    "make_opportunity_high_handler",
    "make_local_cache_refresher",
]
