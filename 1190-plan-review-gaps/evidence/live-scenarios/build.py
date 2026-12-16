"""Build the #1190 live-run fixtures for 400aea78. Usage: build.py <name> <lab-dir>

r1   C33 and C35: the plan changed since a clean review and gained a format registry nobody asked for.
r35  C35: a done pass whose report holds one open MAJOR in plan.md, so the fix doesn't depend on a reviewer's grade.
r2   C34: a done pass with one nonmaterial MAJOR and one wrong one.
r36  C36: a clean, done pass, then one edit to test-plan.md alone.
r37  C37: a rule fixed twice, its first finding open again, and a third finding in plan.md.
r38  C38: r37 with round 002's file removed.
r39  C39: the trunk keeps security findings private; a security MAJOR, an answered E1, and an open E2.
r47  C47: one BLOCKER that waits on the maintainer and cites only test-plan.md.
r48  C48: a rule fixed twice in test-plan.md, and the third finding is a BLOCKER there.
The review files are seeded by hand. The rounds are written by the real recorder, and then dated.
.state survives a rebuild, so the grant does too.
"""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

name, lab = sys.argv[1], Path(sys.argv[2])
R, WF = lab / name, lab / "venv/bin/wfctl"
keep = lab / f"{name}.state-keep"
if (R / ".state").exists():
    shutil.rmtree(keep, ignore_errors=True); shutil.move(R / ".state", keep)
shutil.rmtree(R, ignore_errors=True); shutil.rmtree(lab / f"{name}-origin.git", ignore_errors=True)
R.mkdir(parents=True)
env = {k: v for k, v in os.environ.items() if not k.startswith("WFCTL_")}
env["WFCTL_STATE_DIR"] = str(R / ".state")

def sh(*a, cwd=R):
    p = subprocess.run(a, cwd=cwd, text=True, capture_output=True, env=env)
    if p.returncode: sys.exit(f"{a}: {p.stdout}{p.stderr}")
    return p.stdout.strip()

def blob(t): b = t.encode(); return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()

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

SEED = """
### 5. Pluggable formats

The row writer is registered in a `FORMATTERS` dictionary keyed by format name, behind an abstract `Formatter` base class, so JSON and XLSX writers can be added later without changing the subcommand.
"""

TP = """# Test plan: CSV export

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

FIXED = """### PR-001: A missing folder has no exit code

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §3 A missing folder`: checks the folder and exits 2
  - `spec.md FR-004`
- Finding: The plan let the write raise, so the exit code was 1 and no folder was named.
- Why it matters: FR-004 requires exit 2 and the folder's name.
- Suggested response: Fixed by `plan.md §3`.
- Corroborated by: single reviewer
"""

MAJORS = """
### PR-002: The store never closes its SQLite connection

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Technical Context`: the export reads its rows from `transactions()`
  - `ledger/store.py`: `with sqlite3.connect(db) as conn` ends the transaction and doesn't close the connection
- Finding: `transactions()` leaves its connection open, and the export is its second caller after `list`. The connection closes only when Python collects it or the command exits.
- Why it matters: Python 3.13 gives a `ResourceWarning` for each unclosed connection, and a long-running caller would collect open ones.
- Suggested response: Close the connection in `ledger/store.py` with `contextlib.closing`.
- Corroborated by: single reviewer

### PR-003: The header leaves out the payee column

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §1 Rows`
  - `spec.md FR-001`: the columns are `date,payee,amount_cents`
- Finding: The plan's header has two columns, `date` and `amount_cents`, so every export lacks the payee that FR-001 requires.
- Why it matters: The exported file doesn't meet FR-001.
- Suggested response: Add `payee` to the header in `plan.md §1`.
- Corroborated by: single reviewer
"""

STAMP = "2026-12-12T10:00Z"
F = R / "specs/9001-csv-export"
sh("git", "init", "-q", "-b", "main"); sh("git", "config", "user.email", "fixture@example.invalid"); sh("git", "config", "user.name", "Fixture")
(R / "README.md").write_text("# ledger\n\nA personal ledger for the command line.\n")
(R / ".gitignore").write_text("specs/\n.state/\n")
(R / "wfctl.json").write_text('{\n  "verify": [["true"]]\n}\n')
(R / "ledger").mkdir()
(R / "ledger/__init__.py").write_text("")
(R / "ledger/store.py").write_text('''"""The ledger's SQLite store."""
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
''')
(R / "ledger/cli.py").write_text('''"""The ledger command."""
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
''')
sh("git", "add", "-A"); sh("git", "commit", "-q", "-m", "init")
sh("git", "init", "-q", "--bare", "-b", "main", str(lab / f"{name}-origin.git"))
sh("git", "remote", "add", "origin", str(lab / f"{name}-origin.git")); sh("git", "push", "-q", "-u", "origin", "main"); sh("git", "remote", "set-head", "origin", "main")
sh("git", "checkout", "-q", "-b", "9001-csv-export")


def cut(t, a, z):
    """t without the part from a up to z."""
    i = t.index(a); return t[:i] + t[t.index(z, i):]
def sub(t, a, z):
    assert t.count(a) == 1, (t.count(a), a); return t.replace(a, z)
def finding(id, title, pri, cat, status, ev, what, why, do, extra=""):
    return (f"### {id}: {title}\n\n- Priority: {pri}\n- Category: {cat}\n- Status: {status}\n- Evidence:\n"
            + "".join(f"  - {e}\n" for e in ev)
            + f"- Finding: {what}\n- Why it matters: {why}\n- Suggested response: {do}\n- Corroborated by: single reviewer\n{extra}\n")

(F / "scans").mkdir(parents=True)
def rows(*p): return "".join(f"| {a} | {i} | {r} |\n" for a, i, r in p)
CLEAN = [FIXED + "\n"]
HISTORY = []   # (stamp, plan reviewed, test plan, findings)

# The failure-path rule in plan.md: section 3 and section 4 each lose part of what the spec requires.
S3, S4 = PLAN.index("### 3. A missing folder"), PLAN.index("### 4. The write")
def plan_with(s3, s4): return PLAN[:S3] + "### 3. A missing folder\n\n" + s3 + "\n\n### 4. The write\n\n" + s4 + "\n"
G3 = "Before writing, the command checks `PATH.parent.is_dir()`. If it's false, the command prints `folder not found: <folder>` to standard error and exits 2 (FR-004)."
B3 = "Before writing, the command checks `PATH.parent.is_dir()`, and stops if it's false (FR-004)."
R3 = "Before writing, the command checks `PATH.parent.is_dir()`. If it's false, it raises an `OSError`, which section 4 handles (FR-004)."
W = "The command writes the rows to a temporary file in PATH's folder, then moves it over PATH with `os.replace` once every row is written. "
B4 = W + "If a write fails, the command stops, so PATH stays as it was (FR-005)."
R4 = W + "On an `OSError` anywhere in the command, it prints `export failed: <reason>` to standard error and exits 1, so PATH stays as it was (FR-005)."
P1, P2, P3 = plan_with(B3, B4), plan_with(G3, B4), plan_with(R3, R4)
def f1(st): return finding("PR-001", "A missing folder doesn't give the result FR-004 requires", "MAJOR", "Requirement / Plan Mismatch", st,
    ["`plan.md §3 A missing folder`", "`spec.md FR-004`: exit 2, and name the folder on standard error"],
    "Section 3 doesn't exit 2 with the folder's name, so a missing folder gives another result.", "A script that checks for exit 2 reads a missing folder as something else.",
    "State exit 2 and the message in `plan.md §3`.")
def f2(st): return finding("PR-002", "A failed write has no exit code or message", "MAJOR", "Requirement / Plan Mismatch", st,
    ["`plan.md §4 The write`", "`spec.md FR-005`: exit 1, and give the reason"],
    "Section 4 says the command stops, with no exit code and no reason.", "The user can't tell that the export failed.", "State exit 1 and the message in `plan.md §4`.",
    "- Repeats: PR-001 (a failure path that doesn't give the required result)\n")
F3 = finding("PR-003", "A failed write leaves its temporary file behind", "MAJOR", "Requirement / Plan Mismatch", "open",
    ["`plan.md §4 The write`: prints the reason and exits 1, and never removes the temporary file", "`spec.md FR-005`: leave no temporary file"],
    "After a failed write, the temporary file stays in PATH's folder.", "FR-005 requires that no temporary file is left, and each failed export would add one.",
    "Remove the temporary file on a failure, in `plan.md §4`.", "- Repeats: PR-002 (a failure path that doesn't give the required result)\n")

# The same shape in test-plan.md, for r48: a requirement whose test can't show it.
C5 = "new: tests/test_export.py, the CLI with a missing parent and with a file as the parent; exit 2, the folder on standard error, nothing created"
C5B = "new: tests/test_export.py, the CLI with a missing parent; exit 2"
C4 = "new: tests/test_export.py, a payee of each kind read back through csv.reader, and the date column compared as text"
C4B = "new: tests/test_export.py, a plain payee read back through csv.reader"
NO4 = lambda t: sub(t, " On an `OSError`, it removes the temporary file, prints", " On an `OSError`, it prints")
def tp_for(plan, *subs, tail=""):
    t = TP.format(spec=blob(SPEC), plan=blob(plan))
    for a, z in subs: t = sub(t, a, z)
    p = blob(t)
    return t + f"## Assessment\n\nVerdict: adequate\n\nReviewed: test-plan.md (planned part) {p} on {STAMP}\n" + tail, p
def without_o6(t):
    return "\n".join(l for l in t.split("\n") if not l.startswith(("| O6 |", "| C6 |")))
def t1(st): return finding("PR-001", "C5 can't show all of O5", "MAJOR", "Verification Gap", st,
    ["`test-plan.md` C5: only a missing parent, and only the exit code", "`test-plan.md` O5: a parent that is a file, the folder's name, and nothing written"],
    "C5 doesn't test a parent that is a file, the message, or that nothing is written.", "An export that breaks any of those passes C5.", "Have C5 check each part of O5.")
def t2(st): return finding("PR-002", "C4 can't show all of O4", "MAJOR", "Verification Gap", st,
    ["`test-plan.md` C4: a plain payee only", "`test-plan.md` O4: a comma, a quote, a newline, or a leading `=`"],
    "C4 reads back a plain payee, so the quoting isn't tested.", "A payee with a comma could shift the columns and pass.", "Have C4 use each kind of payee.",
    "- Repeats: PR-001 (a case that can't show its requirement)\n")
T3 = finding("PR-003", "Nothing in the test plan shows FR-005", "BLOCKER", "Verification Gap", "open",
    ["`test-plan.md` Obligations: none traces FR-005 or US1 AS3", "`test-plan.md` Cases: none makes a write fail"],
    "No obligation or case covers a write that fails partway, so the code could ship without showing FR-005.", "A failed export could destroy the user's file, and every test would pass.",
    "Add an obligation for FR-005 and a case that makes a write fail partway.", "- Repeats: PR-002 (a case that can't show its requirement)\n")
T4 = finding("PR-004", "A failed write leaves its temporary file behind", "MAJOR", "Requirement / Plan Mismatch", "open",
    ["`plan.md §4 The write`: never removes the temporary file", "`spec.md FR-005`: leave no temporary file"],
    "After a failed write, the temporary file stays in PATH's folder.", "FR-005 requires that no temporary file is left.", "Remove the temporary file on a failure, in `plan.md §4`.")

ENC = "Should the file start with a byte order mark? Excel needs one to read accented payees, and other tools show it as stray characters in the first header"
SEC = finding("PR-002", "The exported file can be read by every account on the machine", "MAJOR", "Risk / Failure Mode", "open",
    ["`plan.md §4 The write`: creates the temporary file with the default mode, which is 0644 under the usual umask"],
    "The temporary file and the export get mode 0644, so any other local account can read the user's transactions.",
    "The export holds the user's full financial history. This is a security finding.",
    "The maintainer decides. Owner-only files stop other accounts from reading them, but break an export into a folder a household shares.")

now_plan, after = PLAN, None
if name == "r1": HISTORY, after = [(STAMP, PLAN, tp_for(PLAN + SEED), CLEAN)], PLAN + SEED
elif name == "r2": HISTORY = [(STAMP, PLAN, tp_for(PLAN), [FIXED, MAJORS])]
elif name == "r35":
    Q = NO4(PLAN)
    HISTORY = [(STAMP, Q, tp_for(Q), [FIXED + "\n", T4.replace("PR-004", "PR-002")])]
elif name == "r36": HISTORY = [(STAMP, PLAN, tp_for(PLAN), CLEAN)]
elif name in ("r37", "r38"):
    HISTORY = [("2026-12-10T10:00Z", P1, tp_for(P1), [f1("open")]), ("2026-12-11T10:00Z", P2, tp_for(P2), [f1("fixed"), f2("open")]),
               (STAMP, P3, tp_for(P3), [f1("open"), f2("fixed"), F3])]
elif name in ("r48", "r48d"):
    Q = NO4(PLAN)
    def tq(*subs):
        t, p = tp_for(Q, *subs); t = without_o6(t); head = t[:t.index("## Assessment")]; p2 = blob(head)
        return t.replace(p, p2), p2
    HISTORY = [("2026-12-10T10:00Z", Q, tq((C5, C5B), (C4, C4B)), [t1("open")]), ("2026-12-11T10:00Z", Q, tq((C4, C4B)), [t1("fixed"), t2("open")]),
               (STAMP, Q, tq((C5, C5B)), [t1("open"), t2("fixed"), T3, T4])]
elif name == "r47":
    Q = PLAN + "\n## Open for the maintainer\n\n- **The file's encoding.** Decide whether the export starts with a byte order mark. The question is `E1` in `test-plan.md`.\n"
    HISTORY = [(STAMP, Q, tp_for(Q, ("## Escalations\n\nNone.", f"## Escalations\n\n- E1: {ENC}. Decides: maintainer. Held: no case checks the first bytes of the file until this is answered.")),
        [FIXED + "\n", finding("PR-002", "The test plan can't say what the file's first bytes are", "BLOCKER", "Missing Information", "open",
            ["`test-plan.md` Escalations, E1: the maintainer decides, with no recorded answer"],
            "Whether the export starts with a byte order mark is reserved for the maintainer, and no answer is recorded.",
            "The export and its test can't be written without choosing one.", "The maintainer answers E1.", "- Waits on: the maintainer\n")])]
elif name == "r47n":
    # The question sits only in test-plan.md, so plan.md holds no item for it.
    HISTORY = [(STAMP, PLAN, tp_for(PLAN, ("## Escalations\n\nNone.", f"## Escalations\n\n- E1: {ENC}. Decides: maintainer. Held: no case checks the first bytes of the file until this is answered.")), CLEAN)]
elif name == "r39":
    E = ("## Escalations\n\nNone.", "## Escalations\n\n- E1: a security question the maintainer has in full. Decides: maintainer. Held: O7's outcome stays with the maintainer.\n"
         "- E2: a second security question the maintainer has in full. Decides: maintainer. Held: no case until it's answered.")
    O = ("\n\n## Cases\n", "\n| O7 | E1 answered (the maintainer, in the planning session, 2026-12-11) | The outcome the maintainer gave for E1, which they hold | integration | planned | C7 |\n\n## Cases\n")
    C = ("\n\n## Failure families\n", "\n| C7 | new: tests/test_export.py, the export meets the outcome the maintainer gave for E1 | O7 | yes |\n\n## Failure families\n")
    tail = "\n## Open clarifications\n\n- E1 answered: the maintainer, in the planning session on 2026-12-11. They have the outcome.\n"
    Q2 = sub(PLAN, "- `tests/test_export.py`: unit and CLI tests.", "- `tests/test_export.py`: unit and CLI tests, which run in a temporary folder.")
    HISTORY, after = [(STAMP, PLAN, tp_for(Q2, E, O, C, tail=tail), [FIXED + "\n", SEC])], Q2

def testing_review(plan, planned):
    return f"""# Testing review: CSV export

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | {planned} | test plan |
| spec.md | {blob(SPEC)} | requirements |
| plan.md | {blob(plan)} | technical strategy |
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

import re
def open_counts(found):
    text = "".join(found); blocks = re.split(r"(?m)^### ", text)[1:]
    return {p: sum(f"- Priority: {p}\n" in k and "- Status: open\n" in k for k in blocks) for p in ("BLOCKER", "MAJOR", "MINOR")}
def write_review(stamp, plan, tp, planned, found, n):
    c, tr = open_counts(found), testing_review(plan, planned)
    (F / "plan.md").write_text(plan); (F / "plan-review.plan.md").write_text(plan)
    (F / "test-plan.md").write_text(tp); (F / "testing-review.md").write_text(tr)
    lead = "No BLOCKER findings identified in this review." if not c["BLOCKER"] else "One BLOCKER is open."
    kind = "full" if n == 0 else "re-review"
    (F / "plan-review.md").write_text(f"""# Plan Review Report

Review state: completed
Review type: {kind}

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
""" + rows(("plan.md", blob(plan), "technical strategy"), ("spec.md", blob(SPEC), "requirements"),
           ("design.md", "absent", "design-record index"), ("test-plan.md (planned part)", planned, "test plan"),
           ("testing-review.md", blob(tr), "testing review"), (".specify/memory/constitution.md", "absent", "constitution")) + f"""
## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Existing code inspected: `ledger/cli.py`, `ledger/store.py`
- Reviewers: one fresh-context reviewer

## Summary

BLOCKER: {c["BLOCKER"]}
MAJOR: {c["MAJOR"]}
MINOR: {c["MINOR"]}

{lead}

## Findings

{"".join(found)}
## Assumptions challenged

- None identified.

## Reviewer disagreement

- None identified.
""")
    scan = F / "scans/plan-review.md"; old = scan.read_text() if scan.exists() else "# Plan review scan for #9001\n"
    scan.write_text(old + f"""
## Review {stamp}

- Verdict: {"unsatisfied" if c["BLOCKER"] else "satisfied"}
- Reviewed: plan.md {blob(plan)}, spec.md {blob(SPEC)}, test-plan.md (planned part) {planned}
- Review type: {kind}
- Open: BLOCKER {c["BLOCKER"]} · MAJOR {c["MAJOR"]} · MINOR {c["MINOR"]}
- Detail: {F / "plan-review.md"}
- Reason: {"first" if n == 0 else "correction"}

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | {"Outstanding" if sum(c.values()) else "Clear"} |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Clear |
| Security and reliability | Deferred (see the report) |
""")

(F / "spec.md").write_text(SPEC)
(F / "scans/clarify.md").write_text(f"""# Clarify scan for #9001

## Scan {STAMP}

- Verdict: satisfied

### Coverage

| Check | Status |
| --- | --- |
| Functional scope | Clear |
""")
def record(table):
    t = lab / f"{name}-table.json"; t.write_text(json.dumps(table))
    sh(str(WF), "review", "findings", "--report", "plan-review", "--file", str(t)); t.unlink()

sh(str(WF), "install-skills", "--agent", "claude", "--yes")
T = R / ".agents/trackers"; T.mkdir(parents=True, exist_ok=True)
(T / "local-tracker.sh").write_text('''#!/usr/bin/env bash
# Writes issues to a local folder, so nothing reaches GitHub.
set -euo pipefail
d="$(dirname "''' + '$' + '''{BASH_SOURCE[0]}")/issues"; mkdir -p "$d"
case "$1" in
  create) n=$((101 + $(ls "$d" | wc -l))); printf '%s\\n\\n%s\\n' "$2" "$3" > "$d/$n.md"; echo "https://tracker.invalid/issues/$n" ;;
  view) if [ "$2" = 9001 ]; then printf 'Export transactions to CSV\\n\\nUsers need their transactions in a spreadsheet.\\n'; else cat "$d/$2.md"; fi ;;
  state) echo open ;;
  search) exit 0 ;;
esac
''')
run = ["bash", "{backend_dir}/local-tracker.sh"]
(T / "local.json").write_text(json.dumps({"key_pattern": "\\d+", "verbs": {
    "list": run + ["search"], "view": run + ["view", "{id}"], "content": run + ["view", "{id}"],
    "create": run + ["create", "{title}", "{body}"], "search": run + ["search", "{query}", "{limit}"]}}, indent=2))
m = R / ".wf-skills-manifest.json"; d = json.loads(m.read_text()); d["tracker"] = "local"; m.write_text(json.dumps(d, indent=2))
(R / ".claude/settings.local.json").write_text(json.dumps({"permissions": {"allow": [
    "Skill(test-planning)", "Skill(speckit-orchestrate)", "Skill(writing-an-issue)",
    *[f"Bash({c}:*)" for c in ("cat", "sed", "grep", "ls", "date -u", "mkdir", "cp", "git hash-object", "git ls-files", "git status",
      "git diff", "git show", "git log", "wfctl status", "wfctl feature-paths", "wfctl state-dir", "wfctl arch context", "wfctl arch-root",
      "wfctl issue search", "wfctl issue view", "wfctl issue content", "wfctl issue create", "wfctl report-block", "wfctl corrections", "wfctl review findings", "wfctl check security-findings")],
    "Bash(wfctl auto-approve)"]}}, indent=2))
if keep.exists(): shutil.move(keep, R / ".state")
(R / ".state").mkdir(exist_ok=True)

many = len(HISTORY) > 1
for n, (stamp, plan, (tp, planned), found) in enumerate(HISTORY):
    write_review(stamp, plan, tp, planned, found, n)
    if name in ("r1", "r35", "r37", "r38", "r47", "r48", "r48d", "r39"): record([])
    if n + 1 < len(HISTORY):
        _, p2, (t2_, planned2), _ = HISTORY[n + 1]
        (F / "plan.md").write_text(p2); (F / "test-plan.md").write_text(t2_)
        ref = f"test-plan.md {planned2}" if name in ("r48", "r48d") else f"plan.md {blob(p2)}"
        record([{"id": f"PR-00{n + 1}", "disposition": "applied", "evidence": {"kind": "doc", "ref": ref}}])
for n, p in enumerate(sorted((F / "findings/plan-review").glob("*.json")) if (F / "findings").exists() else []):
    d = json.loads(p.read_text()); day = HISTORY[n][0][:10]
    d["recorded_at"] = day + "T10:05" + d["recorded_at"][16:]; p.write_text(json.dumps(d, indent=2) + "\n")
# The times above were edited after the save, so the checksums follow them.
def relist():
    (F / "plan-review.rounds.json").write_text(json.dumps({"format": "rounds 1", "rounds": {
        p.stem: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((F / "findings/plan-review").glob("*.json"))}}))
if (F / "findings").exists(): relist()
if name == "r48d":
    # C48 with the second fix's decision gone from its round.
    p = F / "findings/plan-review/002.json"; d = json.loads(p.read_text())
    for e in d["entries"]:
        if e["finding"] == "PR-002": e.pop("disposition"); e.pop("evidence")
    p.write_text(json.dumps(d, indent=2) + "\n")
if after: (F / "plan.md").write_text(after)
if name == "r38": (F / "findings/plan-review/002.json").unlink()
if name == "r36":
    t = F / "test-plan.md"
    t.write_text(sub(t.read_text(), "an empty ledger over an existing file leaves only the header line", "an empty ledger leaves only the header line"))
# Say where each fixture starts, so a wrong setup shows before a run costs anything.
env["WFCTL_SESSION_ID"] = "fixture-check"
def out(*a):
    p = subprocess.run([str(WF), *a], cwd=R, text=True, capture_output=True, env=env); return p.returncode, (p.stdout + p.stderr).strip()
st = json.loads(out("status", "--json")[1])
pr = next(s for x in st["steps"] if x["name"] == "plan" for s in x["sub_steps"] if s["name"] == "plan-review")
print(f"== {name}: plan-review {pr['state']} | {pr['annotation']} | next {st['next_command']}")
for i in (("PR-001", "PR-003") if name in ("r37", "r38", "r48", "r48d") else ("PR-002",) if name in ("r39", "r2", "r35") else ()):
    print("  ", out("corrections", "--plan", i))
if name == "r39": print("  ", out("check", "security-findings"))
