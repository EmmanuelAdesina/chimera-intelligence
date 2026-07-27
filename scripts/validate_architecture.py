#!/usr/bin/env python3
"""Repository-enforced architectural boundaries.

Run in CI and locally: python scripts/validate_architecture.py
"""
from __future__ import annotations
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "backend" / "app"
MAX_LINES = 500
# Directional policy: delivery/application orchestrate; domains own business rules;
# infrastructure only implements technical adapters; kernel only owns orchestration.
FORBIDDEN = {
    "infrastructure": ("app.company", "app.opportunity", "app.history", "app.knowledge", "app.capabilities", "app.portfolio", "app.notification", "app.application"),
    "kernel": ("app.capabilities",),
    "domain": ("app.infrastructure", "app.kernel", "app.api", "app.workers"),
}

def imports(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(), filename=str(path))
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import): names.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module: names.append(node.module)
    return names

def module_name(path: Path) -> str:
    relative = path.relative_to(ROOT).with_suffix("")
    parts = relative.parts[:-1] if relative.name == "__init__" else relative.parts
    return ".".join(("app", *parts))


def main() -> int:
    errors: list[str] = []
    graph: dict[str, set[str]] = {}
    modules = {module_name(path) for path in ROOT.rglob("*.py")}
    for path in ROOT.rglob("*.py"):
        relative = path.relative_to(ROOT)
        current = module_name(path)
        graph[current] = set()
        top = relative.parts[0]
        lines = len(path.read_text().splitlines())
        if lines > MAX_LINES:
            errors.append(f"{relative}: {lines} lines exceeds {MAX_LINES}")
        for imported in imports(path):
            if imported in modules:
                graph[current].add(imported)
            if imported == f"app.{top}" or imported.startswith(f"app.{top}."):
                continue
            if any(imported == forbidden or imported.startswith(f"{forbidden}.") for forbidden in FORBIDDEN.get(top, ())):
                errors.append(f"{relative}: forbidden import {imported}")

    visiting: set[str] = set()
    visited: set[str] = set()
    def visit(module: str, trail: list[str]) -> None:
        if module in visiting:
            cycle = trail[trail.index(module):] + [module]
            errors.append("circular import: " + " -> ".join(cycle))
            return
        if module in visited:
            return
        visiting.add(module)
        for dependency in graph.get(module, ()):
            visit(dependency, [*trail, module])
        visiting.remove(module)
        visited.add(module)
    for module in graph:
        visit(module, [])
    if errors:
        print("Architecture validation failed:\n- " + "\n- ".join(errors))
        return 1
    print("Architecture validation passed.")
    return 0
if __name__ == "__main__": raise SystemExit(main())
