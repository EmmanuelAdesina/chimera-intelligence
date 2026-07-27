"""Architecture validation — turns the Engineering Constitution into enforced rules.

Run locally:  ``python scripts/validate_architecture.py``
Run in CI:    see ``.github/workflows/architecture.yml``

Rules (configurable in ``arch.toml``):
  1. Dependency direction. Each layer may only import inward-allowed layers.
     Forbidden cross-layer imports fail the build.
  2. Kernel must stay lightweight: ``kernel/capability`` must NOT import the
     ``capabilities`` domain (it reads snapshots through the global contract).
  3. Max file size (default 500 lines) — prevents god files.
  4. Every domain under ``app/domain/<name>/`` must expose a ``contracts/``
     package, so new domains publish stable interfaces.
  5. No circular imports between top-level packages.

Exits non-zero on any violation.
"""

from __future__ import annotations

import ast
import sys
import tomllib
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "backend" / "app"

# layer -> set of top-level app packages that layer is FORBIDDEN to import.
# (Anything not listed as forbidden is allowed. This keeps the rules additive
# and easy to reason about.)
FORBIDDEN: dict[str, set[str]] = {
    "domain": {"application", "infrastructure", "kernel", "api", "collectors", "notification", "workers"},
    "contracts": {"application", "infrastructure", "kernel", "api", "collectors", "notification", "workers"},
    "infrastructure": {"application", "kernel", "api", "collectors", "notification", "workers"},
    "collectors": {"application", "kernel", "api", "workers", "notification"},
    "notification": {"application", "kernel", "api", "workers", "collectors"},
    "kernel": {"api", "workers"},
    "application": set(),  # orchestrates everything; may import ports from any lower layer
    "api": set(),          # delivery/composition edge
    "workers": set(),
}

# Specific forbidden source-module -> imported-module-substring pairs.
TARGETED_FORBIDDEN: list[tuple[str, str]] = [
    # The kernel reads capability state through the global CapabilitySnapshot
    # contract; it must never reach into the capabilities business domain.
    ("app.kernel.capability", "app.domain.capabilities"),
]


@dataclass
class Violation:
    file: Path
    line: int
    rule: str
    detail: str


@dataclass
class Graph:
    edges: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))


def layer_of(module: str) -> str | None:
    """Top-level app package, e.g. ``app.domain.company.x`` -> ``domain``."""
    parts = module.split(".")
    if len(parts) < 2 or parts[0] != "app":
        return None
    return parts[1]


def imports_in(path: Path) -> list[tuple[int, str]]:
    """Return (line_no, imported_module) for every ``app.*`` import in the file."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError as exc:
        print(f"SYNTAX ERROR in {path}: {exc}", file=sys.stderr)
        sys.exit(2)

    out: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("app."):
                    out.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod.startswith("app."):
                out.append((node.lineno, mod))
    return out


def check_direction(violations: list[Violation]) -> None:
    for path in APP.rglob("*.py"):
        rel = path.relative_to(APP.parent)
        src_module = "app." + ".".join(rel.with_suffix("").parts)
        src_layer = layer_of(src_module)
        if src_layer is None or src_layer not in FORBIDDEN:
            continue
        forbidden = FORBIDDEN[src_layer]
        for line, imported in imports_in(path):
            tgt_layer = layer_of(imported)
            if tgt_layer and tgt_layer in forbidden:
                violations.append(Violation(
                    path, line, "dependency-direction",
                    f"{src_layer}/ must not import {tgt_layer}/: {src_module} -> {imported}",
                ))
        for src_prefix, forbidden_sub in TARGETED_FORBIDDEN:
            if src_module.startswith(src_prefix):
                for line, imported in imports_in(path):
                    if imported.startswith(forbidden_sub):
                        violations.append(Violation(
                            path, line, "kernel-lightweight",
                            f"{src_prefix}* must not import {forbidden_sub} (use the global contract): {imported}",
                        ))


def check_file_size(violations: list[Violation], limit: int) -> None:
    for path in APP.rglob("*.py"):
        count = sum(1 for _ in path.read_text(encoding="utf-8").splitlines())
        if count > limit:
            violations.append(Violation(
                path, count, "max-file-size",
                f"{count} lines exceeds limit of {limit}",
            ))


def check_domain_contracts(violations: list[Violation]) -> None:
    domain_root = APP / "domain"
    if not domain_root.is_dir():
        return
    # `shared` holds cross-cutting primitives, not a business domain, so it is
    # exempt from the contracts requirement.
    exempt = {"shared"}
    for child in sorted(domain_root.iterdir()):
        if not child.is_dir() or child.name.startswith("_") or child.name in exempt:
            continue
        contracts = child / "contracts"
        if not contracts.is_dir() or not any(contracts.glob("*.py")):
            violations.append(Violation(
                child, 0, "domain-contracts",
                f"domain/{child.name}/ must expose a contracts/ package with interfaces/ports",
            ))


def check_cycles(violations: list[Violation]) -> None:
    graph: dict[str, set[str]] = defaultdict(set)
    for path in APP.rglob("*.py"):
        rel = path.relative_to(APP.parent)
        src_module = "app." + ".".join(rel.with_suffix("").parts)
        src_layer = layer_of(src_module)
        if src_layer is None:
            continue
        for _line, imported in imports_in(path):
            tgt_layer = layer_of(imported)
            if tgt_layer and tgt_layer != src_layer:
                graph[src_layer].add(tgt_layer)

    # DFS cycle detection over the layer graph.
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}

    def visit(node: str, stack: list[str]) -> bool:
        color[node] = GRAY
        stack.append(node)
        for nxt in graph.get(node, ()):
            if color.get(nxt, WHITE) == GRAY:
                cycle = stack[stack.index(nxt):] + [nxt]
                violations.append(Violation(APP, 0, "circular-dependency",
                                            " -> ".join(cycle)))
                return True
            if color.get(nxt, WHITE) == WHITE and visit(nxt, stack):
                return True
        stack.pop()
        color[node] = BLACK
        return False

    for node in list(graph):
        if color[node] == WHITE:
            visit(node, [])


def load_config() -> dict:
    cfg_path = ROOT / "arch.toml"
    if cfg_path.exists():
        return tomllib.loads(cfg_path.read_text(encoding="utf-8"))
    return {}


def main() -> int:
    cfg = load_config()
    max_lines = cfg.get("max_file_lines", 500)

    violations: list[Violation] = []
    check_direction(violations)
    check_file_size(violations, max_lines)
    check_domain_contracts(violations)
    check_cycles(violations)

    if not violations:
        print(f"✓ architecture OK ({max_lines}-line limit, {sum(1 for _ in APP.rglob('*.py'))} modules)")
        return 0

    print(f"✗ {len(violations)} architecture violation(s):\n", file=sys.stderr)
    by_rule: dict[str, list[Violation]] = defaultdict(list)
    for v in violations:
        by_rule[v.rule].append(v)
    for rule, items in by_rule.items():
        print(f"== {rule} ({len(items)}) ==", file=sys.stderr)
        for v in items:
            try:
                loc = v.file.relative_to(ROOT)
            except ValueError:
                loc = v.file
            print(f"  - {loc}:{v.line}  {v.detail}", file=sys.stderr)
        print(file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
