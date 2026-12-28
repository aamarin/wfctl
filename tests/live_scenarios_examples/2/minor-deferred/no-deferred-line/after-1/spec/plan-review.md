# Plan Review Report

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 10a984c2b0e3c1070cc9805d330cdcdb9d4e7d7d | technical strategy |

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
