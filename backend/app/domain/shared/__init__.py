"""Shared, reusable value objects — no single domain owner.

Only genuinely cross-cutting primitives belong here. Anything specific to a
domain lives in that domain's `value_objects/`.
"""

from app.domain.shared.value_objects.identifier import Identifier
from app.domain.shared.value_objects.timestamp import Timestamp

__all__ = ["Identifier", "Timestamp"]
