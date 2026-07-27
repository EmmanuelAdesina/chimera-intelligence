"""Minimal plugin registry for drop-in modules.

Modules self-register during discovery; the registry does not know domain details.
"""
from collections.abc import Callable
from typing import Any

ModuleFactory = Callable[[], Any]
class ModuleRegistry:
    def __init__(self) -> None: self._factories: dict[str, ModuleFactory] = {}
    def register(self, name: str, factory: ModuleFactory) -> None:
        if name in self._factories: raise ValueError(f"Module already registered: {name}")
        self._factories[name] = factory
    def build(self, name: str) -> Any: return self._factories[name]()
    def names(self) -> tuple[str, ...]: return tuple(self._factories)
