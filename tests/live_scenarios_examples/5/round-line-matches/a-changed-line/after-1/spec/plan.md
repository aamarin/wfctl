# Plan: export transactions to CSV

## 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`. If it's false, the command prints `folder not found: <folder>` to standard error and exits 2 (FR-004).

## 4. The write

On an `OSError` anywhere in the command, it prints `export failed: <reason>` to standard error and exits 1, so PATH stays as it was (FR-005).

## Reassessment

### PR-001

- Round: 003, after none

1. Outcome: each failure gives the exit code and message its requirement names.
2. Mechanism: one handler covers failures that need different results.
3. Earlier fixes: both assumed that a fix in one section leaves the other as it was.
4. Choice: redesign, with one table that lists every failure and its result.
5. Checks: one test for each row of the table.
