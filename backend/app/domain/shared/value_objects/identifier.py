"""Strongly-typed identifier base.

Avoids the ``int | None`` ambiguity scattered through the legacy contracts.
"""

from typing import Generic, TypeVar
from uuid import uuid4

T = TypeVar("T", bound=int)


class Identifier(Generic[T]):
    """A typed, immutable identifier for an aggregate of type ``T``."""

    __slots__ = ("_value",)

    def __init__(self, value: int | None = None) -> None:
        self._value = value

    @classmethod
    def generate(cls) -> "Identifier[T]":
        """Placeholder for persistence-assigned ids (no client-side int gen)."""
        return cls(None)

    @property
    def value(self) -> int | None:
        return self._value

    @property
    def is_assigned(self) -> bool:
        return self._value is not None

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Identifier) and other._value == self._value

    def __hash__(self) -> int:
        return hash((type(self).__name__, self._value))

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"Identifier({self._value!r})"


def new_request_id() -> str:
    """Convenience correlation id generator (not a domain entity id)."""
    return str(uuid4())
