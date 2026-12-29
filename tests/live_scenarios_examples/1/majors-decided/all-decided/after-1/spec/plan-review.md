# Plan Review Report

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 20509ee52dbee28c88695775ebfb98070489d814 | technical strategy |

## Findings

### PR-001: A missing folder has no exit code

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

### PR-002: A failed write leaves its temporary file behind

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §4 The write`: never removes the temporary file
  - `spec.md FR-005`: leave no temporary file
- Finding: After a failed write, the temporary file stays in PATH's folder.
- Why it matters: FR-005 requires that no temporary file is left.
- Suggested response: Remove the temporary file on a failure, in `plan.md §4`.
- Corroborated by: single reviewer

### PR-003: The store never closes its SQLite connection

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
