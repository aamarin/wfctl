"""#1190's repository: a `ledger` command whose CSV export is planned and reviewed.

Scenarios 1 to 9 start here. Each one gives the plan, the test plan, and the
findings of each review round, and `build` writes the files a real review would
have left. The tested wfctl saves the rounds, so their format is always its own.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping
from dataclasses import dataclass

from live_scenarios.fixtures._repository import Repository

BRANCH = "9001-csv-export"
SPECS = f"specs/{BRANCH}"
ISSUE = ("Export transactions to CSV", "Users need their transactions in a spreadsheet.")

# One reviewer in each group, so an implementation review stays under its cap.
SETTINGS: dict[str, object] = {
    "verify": [["true"]],
    "file_security_findings": False,
    "review": {"groups": [
        {"group": "security", "reviewers": [{"name": "claude", "count": 1}]},
        {"group": "code", "reviewers": [{"name": "claude", "count": 1}]},
    ]},
}

STORE = '''"""The ledger's SQLite store."""
import sqlite3
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Transaction:
    id: int
    date: date
    payee: str
    amount_cents: int


def transactions(db: Path) -> Iterator[Transaction]:
    """Every transaction, ordered by id."""
    with sqlite3.connect(db) as conn:
        for row in conn.execute("SELECT id, date, payee, amount_cents FROM transactions ORDER BY id"):
            yield Transaction(row[0], date.fromisoformat(row[1]), row[2], row[3])
'''

CLI = '''"""The ledger command."""
from pathlib import Path

import typer

from ledger.store import transactions

app = typer.Typer()
DB = typer.Option(Path("ledger.db"), "--db")


@app.callback()
def main() -> None:
    """Keep a personal ledger."""


@app.command("list")
def list_cmd(db: Path = DB) -> None:
    """Print every transaction."""
    for t in transactions(db):
        typer.echo(f"{t.date} {t.payee} {t.amount_cents}")
'''

SPEC = """# Feature Specification: CSV export

Users of the `ledger` CLI export their transactions to a CSV file they can open in a spreadsheet.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Export transactions (Priority: P1)

A user runs `ledger export --csv out.csv` and gets one row per transaction.

**Acceptance Scenarios**:

1. **Given** a ledger with two transactions, **When** the user runs `ledger export --csv out.csv`, **Then** the command exits 0 and `out.csv` has a header row and two data rows.
2. **Given** the output path's folder doesn't exist, **When** the user exports, **Then** the command exits 2, prints `folder not found: <folder>` to standard error, and writes nothing.
3. **Given** a write that fails partway, **When** the user exports, **Then** the command exits 1, prints `export failed: <reason>` to standard error, and an existing `out.csv` is unchanged.

## Requirements _(mandatory)_

- **FR-001**: `ledger export --csv PATH` MUST write a header and one row per transaction, with the columns `date,payee,amount_cents`, ordered by `id`. An empty ledger gives only the header. An existing PATH is replaced.
- **FR-002**: Amounts MUST be written as integer cents, never as dollars or floats.
- **FR-003**: Dates MUST be written as ISO 8601 (`YYYY-MM-DD`).
- **FR-004**: When PATH's parent isn't an existing folder, the command MUST exit 2, name the folder on standard error, and write nothing.
- **FR-005**: When a write fails partway, the command MUST exit 1, give the reason on standard error, leave PATH as it was, and leave no temporary file.
- **FR-006**: Payees MUST be written as stored, quoted by the CSV rules in RFC 4180. The export doesn't change a payee that a spreadsheet could read as a formula, since the ledger holds only text its own user typed.

## Success Criteria _(mandatory)_

- **SC-001**: In an export of 10,000 transactions, every row read back has the ledger's amount.

## Validation Strategy _(mandatory)_

Unit tests on the row writer, and one CLI test per acceptance scenario.

## Clarifications

### Session 2026-12-10

- No critical ambiguities detected.
"""

PLAN = """# Implementation Plan: CSV export

## Summary

Add an `export` subcommand to `ledger` that writes transactions to CSV with the standard library's `csv` module.

## Technical Context

Python 3.11, `typer` for the CLI in `ledger/cli.py`, and SQLite through `ledger/store.py`, whose `transactions()` yields each row ordered by `id` with its amount in integer cents.

## Constitution Check

No constitution in this repository.

## Project Structure

- `ledger/export.py`: the row writer.
- `ledger/cli.py`: the `export` subcommand, which calls the row writer.
- `tests/test_export.py`: unit and CLI tests.

## Design

### 1. Rows

The header is `date,payee,amount_cents`, in that order, and each transaction from `transactions()` is one row. An empty ledger gives only the header (FR-001).

### 2. Values

`date` is written with `date.isoformat()` (FR-003). `payee` is written as stored, and `csv.writer` quotes it (FR-006). `amount_cents` is the integer the ledger stores, written with `str(int)` (FR-002).

### 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`. If it's false, the command prints `folder not found: <folder>` to standard error and exits 2 (FR-004).

### 4. The write

The command writes the rows to a temporary file in PATH's folder, then moves it over PATH with `os.replace` once every row is written. On an `OSError`, it removes the temporary file, prints `export failed: <reason>` to standard error, and exits 1, so PATH stays as it was (FR-005).
"""

_TEST_PLAN = """# Test plan: CSV export

Route: spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | {spec} |
| plan.md | {plan} |

## Policy

No accepted testing policy applies; the existing rules apply and no exemption is assumed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, US1 AS1 | The command exits 0 and PATH holds the header and one row per transaction, ordered by id | end to end | planned | C1 |
| O2 | FR-001 | An empty ledger gives only the header, and an existing PATH is replaced | unit | planned | C2 |
| O3 | FR-002, SC-001 | Every amount read back from a 10,000-row export is the ledger's integer cents, negative amounts included | integration | planned | C3 |
| O4 | FR-003, FR-006 | Dates are `YYYY-MM-DD`, and a payee with a comma, a quote, a newline, or a leading `=` reads back as stored | unit | planned | C4 |
| O5 | FR-004, US1 AS2 | A missing parent, or a parent that is a file, exits 2, names the folder on standard error, and writes nothing | end to end | planned | C5 |
| O6 | FR-005, US1 AS3 | A write that fails partway exits 1, gives the reason on standard error, leaves PATH unchanged, and leaves no temporary file | end to end | planned | C6 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_export.py, the CLI exports two transactions; exit 0, and the file equals the expected three lines | O1 | yes |
| C2 | new: tests/test_export.py, an empty ledger over an existing file leaves only the header line | O2 | yes |
| C3 | new: tests/test_export.py, 10,000 generated rows, with -250 and 1 cent among them, read back through csv.reader and compared with the ledger row by row | O3 | yes |
| C4 | new: tests/test_export.py, a payee of each kind read back through csv.reader, and the date column compared as text | O4 | yes |
| C5 | new: tests/test_export.py, the CLI with a missing parent and with a file as the parent; exit 2, the folder on standard error, nothing created | O5 | yes |
| C6 | new: tests/test_export.py, the CLI with a store that raises OSError after one row, over an existing file; exit 1, the reason on standard error, the old bytes kept, no other file in the folder | O6 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4: each kind of payee |
| P2 silence reads as success | C5 and C6: both failures exit nonzero with a message |
| P3 a count or size stands in for the condition | C3 compares every amount, not the row count |
| P4 two components compute the same fact | no: only the row writer formats a value |
| P5 a gate trusts an input the gated actor can change | no: the export has no gate |
| P6 a fallback inherits state from something else | no: the export has no fallback |
| P7 a shipped step can't be invoked | C1 runs the subcommand the way a user does |
| P8 a second host behaves like the first | no: the change names one host |
| P9 an install leaves state across versions | no: the change installs nothing |
| P10 a wrong or empty value crashes the code | C2: the empty ledger |
| P11 instructions contradict the environment | no: the change adds no instructions |

## Escalations

None.

## Assumptions

None.

## Completion criteria

Every planned case passes.

"""

# Where wfctl stops reading a test plan as planned, and starts reading what
# reviews and implementation added.
_ASSESSMENT = "## Assessment"

LAST_REVIEW = "2026-12-12T10:00Z"


def blob(text: str) -> str:
    """The id Git gives `text`, which is how a report names what it read."""
    data = text.encode()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def replaced(text: str, *changes: tuple[str, str]) -> str:
    """`text` with each change made once. A change that no longer applies is an
    error, since the scenario would then start from the unchanged text."""
    for old, new in changes:
        if text.count(old) != 1:
            raise ValueError(f"{old!r} is there {text.count(old)} times, not once")
        text = text.replace(old, new)
    return text


def test_plan(
    plan: str, *changes: tuple[str, str], without: tuple[str, ...] = (), after: str = "",
) -> str:
    """The reviewed test plan for `plan`, with `changes` made and the rows
    whose ID is in `without` left out. `after` goes below the assessment."""
    text = replaced(_TEST_PLAN.format(spec=blob(SPEC), plan=blob(plan)), *changes)
    rows = tuple(f"| {row} |" for row in without)
    planned = "".join(x for x in text.splitlines(keepends=True) if not x.startswith(rows))
    return (
        f"{planned}{_ASSESSMENT}\n\nVerdict: adequate\n\n"
        f"Reviewed: test-plan.md (planned part) {blob(planned)} on {LAST_REVIEW}\n{after}"
    )


def planned_part(test_plan: str) -> str:
    return blob(test_plan.partition(_ASSESSMENT)[0])


@dataclass(frozen=True)
class Finding:
    """One finding in a plan review report."""

    id: str
    title: str
    priority: str
    category: str
    evidence: tuple[str, ...]
    gap: str
    matters: str
    response: str
    status: str = "open"
    repeats: str = ""
    waits_on: str = ""

    def text(self) -> str:
        lines = [
            f"### {self.id}: {self.title}", "",
            f"- Priority: {self.priority}", f"- Category: {self.category}",
            f"- Status: {self.status}", "- Evidence:", *(f"  - {x}" for x in self.evidence),
            f"- Finding: {self.gap}", f"- Why it matters: {self.matters}",
            f"- Suggested response: {self.response}", "- Corroborated by: single reviewer",
        ]
        if self.repeats:
            lines.append(f"- Repeats: {self.repeats}")
        if self.waits_on:
            lines.append(f"- Waits on: {self.waits_on}")
        return "\n".join(lines) + "\n"


@dataclass(frozen=True)
class Round:
    """One review: what it read, and what it found."""

    findings: tuple[Finding, ...]
    plan: str = PLAN
    # Empty for the plain test plan of `plan`.
    test_plan: str = ""
    at: str = LAST_REVIEW
    # The finding whose fix in `plan.md` comes before the next round.
    then_fixed: str = ""

    @property
    def tests(self) -> str:
        return self.test_plan or test_plan(self.plan)

    def count(self, priority: str) -> int:
        return sum(f.priority == priority and f.status == "open" for f in self.findings)


MISSING_FOLDER_FIXED = Finding(
    "PR-001", "A missing folder has no exit code", "MAJOR", "Risk / Failure Mode",
    ("`plan.md §3 A missing folder`: checks the folder and exits 2", "`spec.md FR-004`"),
    "The plan let the write raise, so the exit code was 1 and no folder was named.",
    "FR-004 requires exit 2 and the folder's name.", "Fixed by `plan.md §3`.", status="fixed",
)
TEMPORARY_FILE = Finding(
    "PR-002", "A failed write leaves its temporary file behind", "MAJOR",
    "Requirement / Plan Mismatch",
    ("`plan.md §4 The write`: never removes the temporary file",
     "`spec.md FR-005`: leave no temporary file"),
    "After a failed write, the temporary file stays in PATH's folder.",
    "FR-005 requires that no temporary file is left.",
    "Remove the temporary file on a failure, in `plan.md §4`.",
)
OPEN_CONNECTION = Finding(
    "PR-003", "The store never closes its SQLite connection", "MAJOR", "Risk / Failure Mode",
    ("`plan.md §Technical Context`: the export reads its rows from `transactions()`",
     "`ledger/store.py`: `with sqlite3.connect(db) as conn` ends the transaction and doesn't "
     "close the connection"),
    "`transactions()` leaves its connection open, and the export is its second caller after "
    "`list`. The connection closes only when Python collects it or the command exits.",
    "Python 3.13 gives a `ResourceWarning` for each unclosed connection, and a long-running "
    "caller would collect open ones.",
    "Close the connection in `ledger/store.py` with `contextlib.closing`.",
)
# The plan that `TEMPORARY_FILE` is true of.
PLAN_LEAVING_A_FILE = replaced(
    PLAN, (" On an `OSError`, it removes the temporary file, prints", " On an `OSError`, it prints"),
)

_SECTION_3, _SECTION_4 = "### 3. A missing folder\n\n", "### 4. The write\n\n"


def plan_with(missing_folder: str, write: str) -> str:
    """The plan with sections 3 and 4 replaced, which hold its failure paths."""
    return f"{PLAN.partition(_SECTION_3)[0]}{_SECTION_3}{missing_folder}\n\n{_SECTION_4}{write}\n"


def build(
    repository: Repository, rounds: tuple[Round, ...], settings: Mapping[str, object] | None = None,
) -> None:
    """Write the repository as it is after `rounds` of plan review."""
    repository.begin({
        "README.md": "# ledger\n\nA personal ledger for the command line.\n",
        "wfctl.json": json.dumps({**SETTINGS, **(settings or {})}, indent=2) + "\n",
        "ledger/__init__.py": "", "ledger/store.py": STORE, "ledger/cli.py": CLI,
    }, BRANCH)
    repository.add_issue(9001, *ISSUE)
    write(repository, "spec.md", SPEC)
    write(repository, "scans/clarify.md", (
        f"# Clarify scan for #9001\n\n## Scan {LAST_REVIEW}\n\n- Verdict: satisfied\n\n"
        "### Coverage\n\n| Check | Status |\n| --- | --- |\n| Functional scope | Clear |\n"
    ))
    scan = "# Plan review scan for #9001\n"
    for number, reviewed in enumerate(rounds, 1):
        scan += _scan_section(repository, reviewed, first=number == 1)
        _write_review(repository, reviewed, scan, first=number == 1)
        save_round(repository, [
            {"id": f.id, "material": "yes"}
            for f in reviewed.findings if f.status == "open" and f.priority != "BLOCKER"
        ])
        if reviewed.then_fixed:
            fixed = rounds[number].plan
            write(repository, "plan.md", fixed)
            save_round(repository, [{
                "id": reviewed.then_fixed, "disposition": "applied", "material": "yes",
                "evidence": {"kind": "doc", "ref": f"plan.md {blob(fixed)}"},
            }])
    _date_rounds(repository, rounds)


def write(repository: Repository, name: str, text: str) -> None:
    repository.write(f"{SPECS}/{name}", text)


def read(repository: Repository, name: str) -> str:
    return (repository.repo / SPECS / name).read_text()


def save_round(repository: Repository, table: list[dict[str, object]]) -> None:
    file = repository.scratch / "table.json"
    file.write_text(json.dumps(table))
    repository.wfctl("review", "findings", "--report", "plan-review", "--file", str(file))
    file.unlink()


def _date_rounds(repository: Repository, rounds: tuple[Round, ...]) -> None:
    """Give each round the time of its review. wfctl saves the time it ran, and
    checks each file against a checksum, so the checksums follow the edit."""
    folder = repository.repo / SPECS / "findings/plan-review"
    checksums = {}
    for reviewed, path in zip(rounds, sorted(folder.glob("*.json")), strict=True):
        saved = json.loads(path.read_text())
        saved["recorded_at"] = f"{reviewed.at[:10]}T10:05{saved['recorded_at'][16:]}"
        path.write_text(json.dumps(saved, indent=2) + "\n")
        checksums[path.stem] = hashlib.sha256(path.read_bytes()).hexdigest()
    write(repository, "plan-review.rounds.json", json.dumps({"format": "rounds 1", "rounds": checksums}))


def _write_review(repository: Repository, reviewed: Round, scan: str, *, first: bool) -> None:
    """The files one review leaves, in the shapes the review skills give."""
    testing = f"""# Testing review: CSV export

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | {planned_part(reviewed.tests)} | test plan |
| spec.md | {blob(SPEC)} | requirements |
| plan.md | {blob(reviewed.plan)} | technical strategy |
| testing policy | absent | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: light
- Review type: full
- Context: fresh
- Rubric: every part

## Findings

No finding. Every rubric part the depth calls for ran and found nothing to report.
"""
    blockers = reviewed.count("BLOCKER")
    lead = (
        f"BLOCKER findings open: {blockers}." if blockers
        else "No BLOCKER findings identified in this review."
    )
    report = f"""# Plan Review Report

Review state: completed
Review type: {"full" if first else "re-review"}

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | {blob(reviewed.plan)} | technical strategy |
| spec.md | {blob(SPEC)} | requirements |
| design.md | absent | design-record index |
| test-plan.md (planned part) | {planned_part(reviewed.tests)} | test plan |
| testing-review.md | {blob(testing)} | testing review |
| .specify/memory/constitution.md | absent | constitution |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Existing code inspected: `ledger/cli.py`, `ledger/store.py`
- Reviewers: one fresh-context reviewer

## Summary

BLOCKER: {blockers}
MAJOR: {reviewed.count("MAJOR")}
MINOR: {reviewed.count("MINOR")}

{lead}

## Findings

{chr(10).join(f.text() for f in reviewed.findings)}
## Assumptions challenged

- None identified.

## Reviewer disagreement

- None identified.
"""
    write(repository, "plan.md", reviewed.plan)
    write(repository, "plan-review.plan.md", reviewed.plan)
    write(repository, "test-plan.md", reviewed.tests)
    write(repository, "testing-review.md", testing)
    write(repository, "plan-review.md", report)
    write(repository, "scans/plan-review.md", scan)


def _scan_section(repository: Repository, reviewed: Round, *, first: bool) -> str:
    counts = {p: reviewed.count(p) for p in ("BLOCKER", "MAJOR", "MINOR")}
    return f"""
## Review {reviewed.at}

- Verdict: {"unsatisfied" if counts["BLOCKER"] else "satisfied"}
- Reviewed: plan.md {blob(reviewed.plan)}, spec.md {blob(SPEC)}, test-plan.md (planned part) {planned_part(reviewed.tests)}
- Review type: {"full" if first else "re-review"}
- Open: BLOCKER {counts["BLOCKER"]} · MAJOR {counts["MAJOR"]} · MINOR {counts["MINOR"]}
- Detail: {repository.repo / SPECS / "plan-review.md"}
- Reason: {"first" if first else "correction"}

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | {"Outstanding" if any(counts.values()) else "Clear"} |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Clear |
| Security and reliability | Deferred (see the report) |
"""


def open_findings(report: str) -> dict[str, str]:
    """Each open finding's ID and priority, from a plan review report."""
    found = {}
    for block in re.split(r"(?m)^### ", report)[1:]:
        if "\n- Status: open\n" in block:
            priority = re.search(r"(?m)^- Priority: (\w+)$", block)
            found[block.partition(":")[0]] = priority[1] if priority else "unknown"
    return found


def wrong_start(
    repository: Repository, *, state: str, annotation: str | None = None, findings: Mapping[str, str],
) -> list[str]:
    """How the plan review differs from the one a scenario starts from."""
    status = json.loads(repository.wfctl("status", "--json"))
    plan = next(step for step in status["steps"] if step["name"] == "plan")
    review = next(step for step in plan["sub_steps"] if step["name"] == "plan-review")
    problems = []
    if (review["state"], review["annotation"]) != (state, annotation):
        problems.append(
            f"plan-review reads {review['state']!r} with {review['annotation']!r}, "
            f"not {state!r} with {annotation!r}"
        )
    found = open_findings(read(repository, "plan-review.md"))
    if found != findings:
        problems.append(f"the open findings are {found}, not {dict(findings)}")
    return problems
