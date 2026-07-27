"""Plugin loader — discovers plugins from Python entry points.

This is the mechanism behind "drop a package, register, restart". A new feature
(e.g. a `github_collector` package) ships an entry point in the
`chimera.plugins` group; on startup the loader discovers and registers it with
no edits to any other module.
"""

from typing import Any

from app.kernel.registry.interface import ModuleRegistry, PluginSpec


def load_plugins(group: str = "chimera.plugins") -> list[PluginSpec]:
    """Return plugin specs declared via packaging entry points.

    Returns an empty list when no entry points are installed (e.g. in tests),
    so the platform runs fine with only built-in features.
    """
    try:
        from importlib.metadata import entry_points
    except Exception:  # pragma: no cover - extremely old interpreters
        return []

    specs: list[PluginSpec] = []
    try:
        eps = entry_points(group=group)
    except TypeError:  # Python <3.10 select API
        eps = entry_points().get(group, [])  # type: ignore[attr-defined]
    for ep in eps:
        factory = ep.load()
        specs.append(PluginSpec(name=ep.name, factory=factory))
    return specs


def install_discovered(registry: ModuleRegistry, group: str = "chimera.plugins") -> list[str]:
    """Discover and register all plugins; returns the names registered."""
    installed: list[str] = []
    for spec in load_plugins(group):
        registry.register_plugin(spec)
        installed.append(spec.name)
    return installed


def register_instance(registry: ModuleRegistry, name: str, instance: Any) -> None:
    """Register an already-constructed module (used by built-in wiring)."""
    registry.register_plugin(PluginSpec(name=name, factory=lambda _kernel: instance))
