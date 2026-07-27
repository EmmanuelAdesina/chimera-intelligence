"""Command/query/event dispatcher.

A thin, synchronous-resolution bus. Commands/queries are registered by name and
resolved from the container at call time. This keeps the kernel's orchestration
surface tiny while letting the application layer expose one handler per file.
"""

from typing import Any, Awaitable, Callable


class Dispatcher:
    """Registry of named async command/query handlers."""

    def __init__(self) -> None:
        self._handlers: dict[str, Callable[..., Awaitable[Any]]] = {}

    def register(self, name: str, handler: Callable[..., Awaitable[Any]]) -> None:
        self._handlers[name] = handler

    def has(self, name: str) -> bool:
        return name in self._handlers

    async def dispatch(self, name: str, **kwargs: Any) -> Any:
        handler = self._handlers.get(name)
        if handler is None:
            raise KeyError(f"No handler registered for '{name}'")
        return await handler(**kwargs)

    def names(self) -> list[str]:
        return list(self._handlers.keys())
