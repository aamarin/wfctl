# Delivery Plan: Store the state dir when a worktree is removed (982)

**Feature**: `982-store-state` | **Date**: 2026-12-06
**Source**: `/home/pfms/wfctl-specs/982-store-state/tasks.md` (42 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 - T042 | `wfctl/_spec_store.py` (modified), `wfctl/cli.py` (modified), `wfctl/session/_state_store.py` (created), `wfctl/session/__init__.py` (modified), `tests/conftest.py` (modified), `tests/test_spec_store.py` (modified), `tests/test_state_store.py` (created), `tests/test_worktree_remove.py` (modified), `pyproject.toml` (modified), `changes/982.addition.md` (created) | L by file count | `wfctl verify` green, every review group reviewed HEAD, `main`'s six required checks pass |

**Rationale**: Single PR. Ten files puts it at L by count, but the behavior
lives in three of them (`_state_store.py`, the hook and command in `cli.py`,
and the rename in `_spec_store.py`), and the rest are tests, a marker, and the
release note. The rename has no user of its own until the state store imports
it, so splitting it out would ship a PR that changes nothing anyone can see,
and the store, the hook, and the command share one result type and one set of
lines.

**PR closes**: `Closes #982`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #982 | T001 - T042; obligations O1 - O18, O20 - O33, O35 - O42 (O19 and O34 are `reused`) | `[982] Add wfctl store state and run it when a worktree is removed` | L by files, M by logic | the one PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and the branch's own issue
already exists, so there's nothing to create.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|--------------|
| 1 | sequential | T001 - T003 | The rename, gated by the spec store suite passing unchanged |
| 2 | sequential | T004 - T011 | The module, the test guard, and the happy path |
| 3 | parallel | T012 - T018 (US3) and T019 - T025 (US1) | Different files: ownership code in `_state_store.py`, the hook in `cli.py` |
| 4 | parallel tests, then sequential | T026 - T039 (US2) | Edits the same early steps of `_state_store.py` as US3, so it follows wave 3 |
| 5 | sequential | T040 - T042 | Release note, quickstart walkthrough, full `wfctl verify` |
