A disposition with extra words still counts as coverage

## Goal

A criterion counts as covered only when its obligation's disposition is written as the plan contract writes it.

## Context

wfctl matches only the start of the cell. `exemption claimed pending` covers its criterion, and so does `planned pending` when a case is listed, so unfinished work reads as covered.

## Visualization

No drawing: one matching rule, and the examples show it.

## Scope

In: the covering dispositions in `wfctl/evidence/_coverage.py`.

Out: `accepted risk` and `withdrawn`, which are read separately.

Depends on PR #1311 merging.

## Decisions and constraints

Verified: `_COVERS.match` accepts `exemption claimed pending` (run at 2b285b02, 2026-12-20).

## Acceptance criteria

- [ ] `planned pending`, `reused pending`, and `exemption claimed pending` are reported as covering nothing. Verified by a test in `tests/test_coverage.py`.

## References

- PR #1311, where CodeRabbit reported this on 2026-12-20
- #1278, which added the check
