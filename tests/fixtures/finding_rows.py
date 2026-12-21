"""The finding rows #1298's unit cases give, as the probes ran them.

The rows are data in `finding-rows.json`. The probes ran every one against the
code before the change, and the tests load the same file, so a test runs the
row the probes checked rather than a copy written by hand. The file's `about`
says what each key means."""
from __future__ import annotations

import json
from pathlib import Path

FILE = Path(__file__).parent / "finding-rows.json"
DATA = json.loads(FILE.read_text(encoding="utf-8"))
ROWS: dict[str, dict] = DATA["rows"]
FILLERS: dict[str, dict] = DATA["fillers"]


def row(case: str) -> dict:
    """One case's entry, raising on a name the file doesn't have, so a renamed
    row fails the test that names it instead of running nothing."""
    if case not in ROWS:
        raise KeyError(f"{case} isn't a row in {FILE.name}")
    return ROWS[case]


CONSEQUENTIAL = ("rejected", "unverified", "deferred", "escalated")
# What an ordinary consequential row carries once #1298 requires it. Tests
# written before then build rows through `judged`, so each keeps testing what
# it was written for instead of the new check.
JUDGED = {"material": "no", "requirement": "AC1: what the finding affects", "decides": "agent"}


def judged(disposition: str, fields: dict, *, security: bool = False) -> dict:
    """`fields` with the judgment a consequential row needs, unless it gives its
    own. A security row leaves out its requirement, since a repository that
    doesn't file them refuses one, and a field given as None is left out too."""
    defaults = {k: v for k, v in JUDGED.items() if not (security and k == "requirement")}
    merged = {**defaults, **fields} if disposition in CONSEQUENTIAL else fields
    return {k: v for k, v in merged.items() if v is not None}


def looks_security(slot: str, kind: str, fields: dict) -> bool:
    """Whether an older test's row is a security finding by its own fields or
    its group, which is how those tests build one."""
    return (slot.startswith(("s", "a")) or kind == "held" or fields.get("security") is True
            or fields.get("vulnerability") in ("confirmed", "weakness"))
