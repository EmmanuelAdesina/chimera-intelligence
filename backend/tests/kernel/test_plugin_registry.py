"""Tests for the kernel module registry & plugin loader (extensibility)."""

from app.kernel.registry import DefaultModuleRegistry, PluginSpec
from app.kernel.registry.plugin_loader import install_discovered, load_plugins


class _FakeCollector:
    platform_name = "fake"

    async def collect(self):
        return []


def test_plugin_spec_registers_and_builds() -> None:
    registry = DefaultModuleRegistry()
    registry.register_plugin(PluginSpec(name="fake", factory=lambda kernel: _FakeCollector()))

    built = registry.build_all(kernel=object())
    assert "fake" in built
    assert isinstance(built["fake"], _FakeCollector)
    assert registry.list_plugins() == ["fake"]


def test_missing_dependency_rejected() -> None:
    registry = DefaultModuleRegistry()
    # Requires a plugin that was never registered.
    try:
        registry.register_plugin(PluginSpec(name="dependent", factory=lambda k: None, requires=("ghost",)))
    except RuntimeError as exc:
        assert "ghost" in str(exc)
    else:
        raise AssertionError("expected RuntimeError for missing dependency")


def test_entry_point_discovery_is_safe_without_installed_plugins() -> None:
    # In the test environment no `chimera.plugins` entry points are installed,
    # so discovery must be an empty list / no-op, never raise.
    assert load_plugins() == []
    registry = DefaultModuleRegistry()
    installed = install_discovered(registry)
    assert installed == []
    assert registry.list_plugins() == []
