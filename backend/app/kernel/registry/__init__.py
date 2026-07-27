"""Kernel module registry + plugin loading."""

from app.kernel.registry.interface import ModuleRegistry, Plugin, PluginSpec
from app.kernel.registry.module_registry import DefaultModuleRegistry

__all__ = ["ModuleRegistry", "Plugin", "PluginSpec", "DefaultModuleRegistry"]
