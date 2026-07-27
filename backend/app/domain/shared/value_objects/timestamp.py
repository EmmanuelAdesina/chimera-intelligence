"""Timestamp value object — normalized to UTC."""

from datetime import datetime, timezone


class Timestamp:
    """Immutable UTC timestamp wrapper."""

    __slots__ = ("_value",)

    def __init__(self, value: datetime | None = None) -> None:
        if value is None:
            value = datetime.now(timezone.utc)
        elif value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        self._value = value

    @property
    def value(self) -> datetime:
        return self._value

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Timestamp) and other._value == self._value

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"Timestamp({self._value.isoformat()})"
