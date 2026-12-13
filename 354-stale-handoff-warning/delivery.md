# Delivery Plan: The next session says when the handoff wasn't refreshed (354)

**Feature**: `354-stale-handoff-warning` | **Date**: 2026-12-13
**Source**: `specs/354-stale-handoff-warning/tasks.md` (16 tasks)
**Parent issue**: #619

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| one PR | T001 - T016 | `wfctl/session/_session.py` (modified), `wfctl/session/_restart.py` (modified), `wfctl/session/__init__.py` (modified), `wfctl/evidence/_events.py` (modified), `wfctl/evidence/__init__.py` (modified), `wfctl/cli.py` (modified), `tests/test_stale_handoff.py` (created), `changes/354.addition.md` (created) | S | `wfctl verify` passes and every review group has reviewed the head |

**Rationale**: Single PR. The warning needs both halves, the fields `end` records and the check `start` runs, so neither half works alone.

**PR closes**: `Closes #354`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #354 | T001 - T016 | `[354] The next session says when the handoff wasn't refreshed` | S | `Closes #354` |

**Grouping pattern**: Single issue
**Rationale**: One PR closes exactly one issue, and the branch's own issue already exists.

**Obligations**: #354 delivers every `planned` obligation in test-plan.md: O1 - O15, O17, and O18. O16 is `reused`.

---

## Parallelization

One wave. The tasks run in order, as tasks.md § Dependencies gives.
