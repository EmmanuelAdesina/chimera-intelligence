"""Collector interface.

Principle 2: Plugin architecture. Every collector is replaceable.
"""

from typing import Any, Protocol

from app.platform.contracts.models import Program


class Collector(Protocol):
    """Contract for bug bounty platform collectors."""

    @property
    def platform_name(self) -> str: ...

    async def collect(self) -> list[Program]: ...
