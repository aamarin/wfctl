# Delivery Plan: One verify at a time in a worktree (1370)

**Feature**: `1370-one-verify-per-worktree` | **Date**: 2026-12-23
**Source**: `/home/pfms/wfctl-specs/1370-one-verify-per-worktree/tasks.md` (25 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 - T025 | `wfctl/_verify.py` (modified), `wfctl/evidence/_fault_copy.py` (modified), `wfctl/agents/skills/end-session/SKILL.md` (modified), `docs/reference.md` (modified), `changes/1370.change.md` (created), `tests/test_verify_lock.py` (created), `tests/test_handoff_records_work_in_flight.py` (modified) | M | `wfctl verify` green, C17 done, every review group reviewed HEAD, `main`'s six required checks pass |

**Rationale**: Single PR. The lock change makes the first two stories pass together, and the handoff wording is one paragraph that the restart exercise tests along with the lock. The branch also carries the accepted record and its drawing.

**PR closes**: `Closes #1370`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1370 | T001 - T025; obligations O1 - O18, O20, and O21 (O19 is `reused`) | `[1370] Refuse a second verify in the same worktree` | M | the one PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and the branch's own issue already exists, so there's nothing to create.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|--------------|
| 0 | sequential | T001 | The existing lock tests pass |
| 1 | sequential | T002 - T010 | One test file, committed failing on assertions |
| 2 | sequential | T011 - T015 | The lock, gated by the lock tests and the existing verify tests |
| 3 | sequential | T016 - T018 | The handoff wording |
| 4 | parallel | T019 and T020 | Different files |
| 5 | sequential | T021 - T025 | Lint and types, the wrong locks, the install, the restart exercise, and the light verify |

A single agent runs the tasks in order.
