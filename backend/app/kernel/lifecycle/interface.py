"""Lifecycle interface — ordered startup/shutdown orchestration."""

from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class LifecycleHooks(Protocol):
    """Ordered startup/shutdown hooks for the platform."""

    async def on_startup(self, kernel: Any) -> None: ...
    async def on_shutdown(self, kernel: Any) -> None: ...
