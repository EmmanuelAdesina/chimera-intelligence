"""Default in-memory module registry."""

from typing import Any

from app.kernel.registry.interface import ModuleRegistry, PluginSpec


class DefaultModuleRegistry:
    """Non-persisted registry of plugin specs and instantiated modules."""

    def __init__(self) -> None:
        self._specs: dict[str, PluginSpec] = {}
        self._instances: dict[str, Any] = {}

    def register_plugin(self, spec: PluginSpec) -> None:
        missing = [r for r in spec.requires if r not in self._specs]
        if missing:
            raise RuntimeError(f"Plugin '{spec.name}' missing dependencies: {missing}")
        self._specs[spec.name] = spec

    def build_all(self, kernel: Any) -> dict[str, Any]:
        """Instantiate every registered plugin in registration order."""
        for name, spec in self._specs.items():
            if name not in self._instances:
                self._instances[name] = spec.factory(kernel)
        return dict(self._instances)

    def get(self, name: str) -> Any:
        return self._instances.get(name)

    def list_plugins(self) -> list[str]:
        return list(self._specs.keys())
