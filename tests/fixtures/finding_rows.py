"""The finding rows #1298's unit cases give, as the probes ran them.

The rows are data in `finding-rows.json`. The probes ran every one against the
code before the change, and the tests load the same file, so a test runs the
row the probes checked rather than a copy written by hand. The file's `about`
says what each key means."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from wfctl.evidence import _rounds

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


def judged(disposition: str, fields: dict, *, security: bool = False, published: bool = False) -> dict:
    """`fields` with the judgment a consequential row needs, unless it gives its
    own. A security row leaves out its requirement, since a repository that
    doesn't file them refuses one, and a field given as None is left out too.
    A security row for a plan or testing round, which is `published`, leaves
    out `decides` as well."""
    dropped = {"requirement", "decides"} if security and published else {"requirement"} if security else set()
    defaults = {k: v for k, v in JUDGED.items() if k not in dropped}
    merged = {**defaults, **fields} if disposition in CONSEQUENTIAL else fields
    return {k: v for k, v in merged.items() if v is not None}


def assessed(spec: Path, table: list[dict], review: str = "plan-review") -> list[dict]:
    """`table` with the materiality #1298 asks of every open MAJOR and MINOR of
    `spec`'s current report: a materiality-only row for each one it leaves out,
    and `material` on each fix it gives without one.

    #1298 refuses a round that leaves one with no materiality, and a disposition
    doesn't stand in for it. Tests written before then leave findings out, or
    fix them, to test something else, so each keeps testing that instead of the
    new refusal. A consequential row gets its judgment from `judged`, and a
    test about a left-out finding gives its own row rather than this one.

    A finding the round already records with `material` gets nothing, since
    a row for it would replace the decision a table recorded again keeps."""
    data, reported = _rounds.load_report(spec, review)
    files = _rounds.round_files(spec, review)
    last = json.loads(files[-1][1].read_text()) if files else {"reports": {}, "entries": []}
    kept = ({e["finding"] for e in last["entries"] if "material" in e}
            if last["reports"].get(f"{review}.md") == hashlib.sha256(data).hexdigest() else set())
    asked = [f.id for f in reported if f.status == "open" and f.severity in ("major", "minor")]
    rows = [{**r, "material": "no"} if isinstance(r, dict) and r.get("id") in asked
            and r.get("disposition") in ("applied", "accepted") and "material" not in r else r
            for r in table]
    given = {r.get("id") for r in table if isinstance(r, dict)} | kept
    return [*rows, *({"id": f, "material": "no"} for f in asked if f not in given)]


def looks_security(slot: str, kind: str, fields: dict) -> bool:
    """Whether an older test's row is a security finding by its own fields or
    its group, which is how those tests build one."""
    return (slot.startswith(("s", "a")) or kind == "held" or fields.get("security") is True
            or fields.get("vulnerability") in ("confirmed", "weakness"))
