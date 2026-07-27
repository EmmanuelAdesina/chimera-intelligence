"""Module registry & plugin interfaces.

A module/feature registers itself once; the kernel discovers it. This is what
makes "Create package -> Register -> Configure -> Done" real: a new collector or
domain registers a plugin here and requires no edits elsewhere.
"""

from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class Plugin(Protocol):
    """A self-registering feature plugin."""

    name: str

    def register(self, kernel: Any) -> None:
        """Wire this plugin into the kernel (container, event bus, etc.)."""
        ...


class PluginSpec:
    """Declarative plugin descriptor (name, factory, optional capabilities)."""

    __slots__ = ("name", "factory", "requires")

    def __init__(self, name: str, factory: Any, requires: tuple[str, ...] = ()) -> None:
        self.name = name
        self.factory = factory
        self.requires = requires


@runtime_checkable
class ModuleRegistry(Protocol):
    """Registry of loaded feature modules and plugins."""

    def register_plugin(self, spec: PluginSpec) -> None: ...
    def get(self, name: str) -> Any: ...
    def list_plugins(self) -> list[str]: ...
