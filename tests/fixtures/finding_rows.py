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
