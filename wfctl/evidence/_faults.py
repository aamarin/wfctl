"""`wfctl fault`: run a patch against the tests in a copy of the commit, and
record what the tests did.

The `faults` key in `wfctl.json` declares the test command and which paths are
tests. wfctl reads it from the trunk, not the branch, since the branch is what
the agent edits (`review-commands-from-trunk.md`).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import NamedTuple

CONFIG_PATH = "wfctl.json"
DEFAULT_TIMEOUT = 600
REPORT_TOKEN = "{report}"
_FIELDS = ("command", "tests", "timeout")


class FaultsConfig(NamedTuple):
    command: tuple[str, ...]
    tests: tuple[str, ...]
    timeout: int


def parse_faults(value: object) -> tuple[FaultsConfig | None, list[str]]:
    """The key's value as a config, or None and the first problem found.

    `check config` and `fault run` both read the key here, so a key that
    `check config` passes can't crash `fault run`. One problem at a time keeps
    each message about one field.
    """
    if not isinstance(value, dict):
        return None, ["faults isn't an object"]
    unknown = sorted(set(value) - set(_FIELDS))
    if unknown:
        return None, [f"faults has an unknown field: {', '.join(unknown)}"]
    if "command" not in value:
        return None, ["faults.command is missing"]
    command = value["command"]
    if not isinstance(command, list) or not command or not all(
        isinstance(t, str) and t for t in command
    ):
        return None, ["faults.command isn't a list of non-empty strings"]
    carrying = sum(1 for t in command if REPORT_TOKEN in t)
    if carrying == 0:
        return None, [
            "faults.command has no token carrying {report}, where the report goes"
        ]
    if carrying > 1:
        return None, [f"faults.command has {carrying} tokens carrying {{report}}; it needs exactly one"]
    tests = value.get("tests")
    if not isinstance(tests, list) or not tests:
        return None, ["faults.tests is missing or empty"]
    if not all(isinstance(p, str) and p for p in tests):
        return None, ["faults.tests holds a pattern that isn't a non-empty string"]
    timeout = value.get("timeout", DEFAULT_TIMEOUT)
    # `bool` is an `int` in Python, and `"timeout": true` is a typo, not one
    # second.
    if isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1:
        return None, ["faults.timeout isn't a positive whole number of seconds"]
    return FaultsConfig(tuple(command), tuple(tests), timeout), []


def faults_config_problems(repo_root: Path) -> list[str]:
    """The problems with the working tree's `faults` key, for `check config`.

    A file that doesn't parse is left to the other readers of `wfctl.json`,
    which already report it.
    """
    path = repo_root / CONFIG_PATH
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return []
    if not isinstance(data, dict) or "faults" not in data:
        return []
    return parse_faults(data["faults"])[1]
