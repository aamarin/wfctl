"""The public surface of the two shared packages, `wfctl.core` and
`wfctl.tracker`, and what importing them costs.

Both re-export through a module-level `__getattr__`, so mypy types a misspelled
name as `object` rather than failing on it, and nothing else checks `__all__`,
the lazy table, and the `TYPE_CHECKING` imports against each other. These
tests are that check, the same one `test_install_package.py` makes for install.
"""
from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

from wfctl import core, tracker

PACKAGES = [core, tracker]


def _type_checking_names(package: ModuleType) -> set[str]:
    """The names the `if TYPE_CHECKING:` block imports, which is what a type
    checker and an IDE read for each re-export's real signature."""
    init = Path(package.__file__ or "")
    tree = ast.parse(init.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.If) and getattr(node.test, "id", None) == "TYPE_CHECKING":
            return {
                alias.asname or alias.name
                for stmt in node.body
                if isinstance(stmt, ast.ImportFrom)
                for alias in stmt.names
            }
    raise AssertionError(f"{init} has no `if TYPE_CHECKING:` block")


def _loaded_after(statement: str) -> set[str]:
    """The wfctl modules a fresh interpreter holds after `statement`."""
    probe = (
        f"{statement}\n"
        "import sys\n"
        "print('\\n'.join(m for m in sys.modules if m.startswith('wfctl')))\n"
    )
    done = subprocess.run(
        [sys.executable, "-c", probe], capture_output=True, text=True, check=True,
    )
    return set(done.stdout.split())


@pytest.mark.parametrize("package", PACKAGES, ids=lambda p: p.__name__)
def test_all_the_lazy_table_and_the_type_checking_block_name_the_same_things(
    package: ModuleType,
) -> None:
    """A name in `_LAZY` but not `__all__` imports fine and is invisible to a
    star import and to mypy's re-export rules; a name in `__all__` but not
    `_LAZY` raises on first use. Either goes unseen until a caller hits it."""
    assert len(package.__all__) == len(set(package.__all__)), "a name is listed twice"
    assert set(package.__all__) == set(package._LAZY)
    assert set(package.__all__) == _type_checking_names(package)


@pytest.mark.parametrize("package", ["core", "tracker"])
def test_every_public_name_is_the_object_its_module_defines(package: str) -> None:
    """A table entry pointing at the wrong module or attribute raises
    `AttributeError` on first use, far from the typo. Run in a fresh
    interpreter, so no test's patch on the package can stand in for the real
    object."""
    probe = (
        "from importlib import import_module\n"
        f"from wfctl import {package} as package\n"
        "for name, (module, attribute) in package._LAZY.items():\n"
        "    defining = import_module(module, package.__name__)\n"
        "    if getattr(package, name) is not getattr(defining, attribute):\n"
        "        print(name)\n"
    )
    done = subprocess.run(
        [sys.executable, "-c", probe], capture_output=True, text=True, check=True,
    )
    assert done.stdout == ""


@pytest.mark.parametrize("package", ["core", "tracker"])
def test_importing_the_package_loads_none_of_its_modules(package: str) -> None:
    """The worktree guard imports `wfctl.core` on every shell command an agent
    runs. One eager re-export would load its module for each of those
    commands, which is the cost `contexts-are-packages` rules out."""
    loaded = _loaded_after(f"import wfctl.{package}")
    assert f"wfctl.{package}" in loaded
    assert not {m for m in loaded if m.startswith(f"wfctl.{package}.")}


def test_one_name_loads_only_the_module_that_defines_it() -> None:
    """`spec_root` is what the guard reads on a refusal. Reading it shouldn't
    load the markdown walker or the atomic writer."""
    loaded = _loaded_after("from wfctl.core import spec_root")
    assert {m for m in loaded if m.startswith("wfctl.core.")} == {
        "wfctl.core._paths", "wfctl.core._manifest",
    }
