"""Static smoke test for the example scripts.

For every example script this checks, without connecting to a tester, that:

* the file compiles, and
* every ``xoa_driver`` import and every module attribute chain used on an
  imported ``xoa_driver`` module (for example ``mgmt.reserve_ports`` or
  ``enums.OnOff.ON``) exists in the installed tdl-xoa-driver.

Usage: python tools/check_examples.py [paths...]
"""

from __future__ import annotations

import ast
import enum
import importlib
import sys
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]

# Legacy or vendored trees that are pinned to other driver versions or do not use it.
EXCLUDED = (
    "test_suites/rfc2544",
    "test_suites/rfc2889",
    "test_suites/rfc3918",
    "integrations/cli_wrappers",
    "integrations/cli_py3_wrapper",
    "tools",
    "tests",
    ".venv",
    "venv",
)


def iter_scripts(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for p in paths:
        candidates = [p] if p.is_file() else sorted(p.rglob("*.py"))
        for f in candidates:
            rel = f.resolve().relative_to(ROOT).as_posix()
            if not rel.startswith(EXCLUDED):
                files.append(f)
    return files


def _walkable(obj: object) -> bool:
    return isinstance(obj, ModuleType) or (isinstance(obj, type) and issubclass(obj, enum.Enum))


def first_missing(obj: object, chain: list[str]) -> str | None:
    """Follow ``chain`` through modules and enums; return the first missing name."""
    for name in chain:
        if not _walkable(obj):
            return None
        if not hasattr(obj, name):
            return name
        obj = getattr(obj, name)
    return None


def attr_chain(node: ast.Attribute) -> tuple[str, list[str]] | None:
    chain: list[str] = []
    cur: ast.expr = node
    while isinstance(cur, ast.Attribute):
        chain.append(cur.attr)
        cur = cur.value
    if isinstance(cur, ast.Name):
        return cur.id, list(reversed(chain))
    return None


def bind_imports(tree: ast.AST, path: Path, errors: list[str]) -> dict[str, object]:
    bound: dict[str, object] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module and node.module.split(".")[0] == "xoa_driver":
            try:
                mod = importlib.import_module(node.module)
            except ImportError as e:
                errors.append(f"{path}:{node.lineno}: cannot import {node.module}: {e}")
                continue
            for alias in node.names:
                if alias.name == "*":
                    continue
                if hasattr(mod, alias.name):
                    bound[alias.asname or alias.name] = getattr(mod, alias.name)
                    continue
                try:
                    bound[alias.asname or alias.name] = importlib.import_module(f"{node.module}.{alias.name}")
                except ImportError:
                    errors.append(f"{path}:{node.lineno}: {node.module} has no '{alias.name}'")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] != "xoa_driver":
                    continue
                try:
                    mod = importlib.import_module(alias.name)
                except ImportError as e:
                    errors.append(f"{path}:{node.lineno}: cannot import {alias.name}: {e}")
                    continue
                if alias.asname:
                    bound[alias.asname] = mod
                else:
                    bound["xoa_driver"] = importlib.import_module("xoa_driver")
    return bound


def check_file(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        compile(tree, str(path), "exec")
    except SyntaxError as e:
        return [f"{path}:{e.lineno}: syntax error: {e.msg}"]

    bound = bind_imports(tree, path, errors)
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load)):
            continue
        parsed = attr_chain(node)
        if not parsed or parsed[0] not in bound:
            continue
        missing = first_missing(bound[parsed[0]], parsed[1])
        if missing:
            dotted = ".".join([parsed[0], *parsed[1]])
            errors.append(f"{path}:{node.lineno}: '{dotted}' not found ('{missing}' missing)")
    return sorted(set(errors))


def main() -> int:
    args = [Path(a).resolve() for a in sys.argv[1:]] or [ROOT]
    scripts = iter_scripts(args)
    errors = [err for f in scripts for err in check_file(f)]
    for err in errors:
        print(err)
    print(f"Checked {len(scripts)} files, {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
