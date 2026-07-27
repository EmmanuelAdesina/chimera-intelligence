"""Global collector extension contract.

A collector is a drop-in plugin. The contract lives here (not inside the
``collectors`` package) so the application layer depends only on this port.
The ``collectors`` package may be deleted and replaced wholesale without
touching any other layer — it merely provides implementations of this port.
"""

from typing import Any, Protocol, runtime_checkable

from app.domain.opportunity.entities.program import Program


@runtime_checkable
class Collector(Protocol):
    """Fetches and normalizes programs from a single external platform."""

    platform_name: str

    async def collect(self) -> list[Program]: ...


@runtime_checkable
class CollectorRegistryPort(Protocol):
    """Registry of available collectors, resolved by name at runtime."""

    def register(self, name: str, collector: type[Collector] | Collector) -> None: ...
    def build(self, name: str, config: dict[str, Any] | None = None) -> Collector: ...
    def list_collectors(self) -> list[str]: ...
