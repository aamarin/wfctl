"""Run the tests whose file names match what this branch changed since `main`.

This is the test step in this repository's `verify_light` list, which `wfctl
verify --light` runs after each review fix. It maps each changed file to test
files by name (`docs/architecture/design/935-light-list-matches-test-names.md`):

1. A test file under `tests/` runs itself.
2. A file under `wfctl/agents/skills/<skill>/` runs `tests/test_<skill>*.py`,
   with dashes in the skill name turned into underscores. Any file under
   `wfctl/agents/` also runs `tests/test_skill_cross_references.py`, since
   most skills and every command have no test file named for them.
3. A module `wfctl/<path>/_<name>.py` or `wfctl/<name>.py`, or a script
   `.github/scripts/<name>.py`, runs
   `tests/test_<name>.py` and `tests/test_<name>_*.py`.
4. A change to `tests/__init__.py`, `tests/conftest.py`, `pyproject.toml`, or
   `uv.lock` runs the whole suite, since it can change any test.
5. Anything under `live_scenarios/`, a saved example under
   `tests/live_scenarios_examples/`, or the helper those tests share runs
   `tests/test_live_scenarios_*.py`. Each check is tested on its examples, and
   neither one has a test file named for it.
6. Any other file selects no tests.

The whole suite, and any selection of two or more files, runs on four workers,
as in the full `verify` list. One file runs without workers. Starting them adds
2 - 3 seconds, so when nothing else is running, they save time once a selection
takes about 7 seconds on one worker (#1402). That limit is higher while other
worktrees run tests, and at eight worktrees every selection timed got slower. The
script can't know a selection's time before pytest starts, and the number of files
tracks it as well as the number of tests or their size does. A quick selection of
two or three files gets a few seconds slower, and a slow single file misses the
speedup. The benchmark couldn't separate a cutoff of two files from one of five, so
it supports two but doesn't prove it's the best.

It measures from where the branch left `main`, not from the last light run, so
it keeps no state between runs. A test it skips is caught by the full run
before the PR, so a miss delays a failure rather than hiding it.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

WHOLE_SUITE = "whole suite"
NOTHING = "no tests match the change"
_WHOLE_SUITE_FILES = {"tests/__init__.py", "tests/conftest.py", "pyproject.toml", "uv.lock"}
_AGENTS = "wfctl/agents/"
_SKILLS = "wfctl/agents/skills/"
_CROSS_REFERENCES = "tests/test_skill_cross_references.py"
_SCENARIOS = ("live_scenarios/", "tests/live_scenarios_examples/", "tests/live_scenarios_support.py")
_SCENARIO_TESTS = "tests/test_live_scenarios_*.py"
_FILES_FOR_WORKERS = 2


def changed_paths(base: str) -> list[str] | None:
    """Paths changed between where the branch left `base` and HEAD, or None
    when git can't compare them, such as a base the clone doesn't have."""
    out = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"], capture_output=True, text=True,
    )
    if out.returncode != 0:
        return None
    return [line for line in out.stdout.splitlines() if line]


def default_base() -> str:
    """`origin/main` when the clone has it, since a local `main` can be stale,
    and `main` otherwise."""
    probe = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", "origin/main"], capture_output=True,
    )
    return "origin/main" if probe.returncode == 0 else "main"


def patterns_for(path: str) -> list[str] | None:
    """The test-file globs one changed path selects, or None for the whole suite."""
    if path in _WHOLE_SUITE_FILES:
        return None
    if path.startswith(_SCENARIOS):
        return [_SCENARIO_TESTS]
    p = Path(path)
    if p.parts[:1] == ("tests",):
        return [path] if p.name.startswith("test_") and p.suffix == ".py" else []
    if path.startswith(_SKILLS):
        skill = Path(path[len(_SKILLS):]).parts[0].replace("-", "_")
        return [_CROSS_REFERENCES, f"tests/test_{skill}*.py"]
    if path.startswith(_AGENTS):
        return [_CROSS_REFERENCES]
    in_package = p.parts[:1] == ("wfctl",)
    if (in_package or p.parts[:2] == (".github", "scripts")) and p.suffix == ".py" \
            and p.name != "__init__.py":
        name = p.stem.removeprefix("_")
        return [f"tests/test_{name}.py", f"tests/test_{name}_*.py"]
    return []


def select(paths: list[str], root: Path) -> list[str] | None:
    """The existing test files the paths select, sorted, or None for the whole suite.

    A selected file that no longer exists, such as a deleted test, is left out,
    since pytest fails on a path it can't find.
    """
    found: set[str] = set()
    for path in paths:
        patterns = patterns_for(path)
        if patterns is None:
            return None
        for pattern in patterns:
            found.update(str(f.relative_to(root)) for f in root.glob(pattern) if f.is_file())
    return sorted(found)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else None)
    parser.add_argument("--base", help="The ref the branch is measured from. "
                        "Defaults to origin/main, then main.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the selection and run nothing.")
    args = parser.parse_args(argv)

    root = Path.cwd()
    base = args.base or default_base()
    paths = changed_paths(base)
    if paths is None:
        # Exit 2, not 1, so the verify record tells a picker that couldn't
        # start apart from tests that failed.
        print(f"can't compare HEAD with {base}: git diff failed", file=sys.stderr)
        return 2
    selection = select(paths, root)
    if selection == []:
        print(NOTHING)
        return 0
    if args.dry_run:
        print(WHOLE_SUITE if selection is None else "\n".join(selection))
        return 0
    parallel = selection is None or len(selection) >= _FILES_FOR_WORKERS
    workers = ["-n", "4"] if parallel else []
    command = [sys.executable, "-m", "pytest", "-q", *workers, *(selection or [])]
    return subprocess.run(command).returncode


if __name__ == "__main__":
    sys.exit(main())
