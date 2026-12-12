# Delivery Plan: Isolated fault and probe runs (880)

**Feature**: `880-isolated-mutation-design` | **Date**: 2026-12-06
**Source**: `/home/pfms/wfctl-specs/880-isolated-mutation-design/tasks.md` (41 tasks)
**Parent issue**: #623

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at pre-open) | T001 - T041 | `wfctl/evidence/_junit.py` (created), `wfctl/evidence/_fault_outcome.py` (created), `wfctl/evidence/_fault_copy.py` (created), `wfctl/evidence/_faults.py` (created), `wfctl/evidence/__init__.py` (modified), `wfctl/_review.py` (modified), `wfctl/cli.py` (modified), `tests/fault_fixture.py` (created), `tests/test_junit.py` (created), `tests/test_fault_outcome.py` (created), `tests/test_fault_run.py` (created), `tests/test_fault_config.py` (created), `tests/test_pipeline_payload_snapshot.py` (modified), `docs/reference.md` (modified), `wfctl.json` (modified), `changes/880.addition.md` (created), and the two records already committed under `docs/architecture/` | L | `pytest`, `ruff`, and `mypy` green, the release note committed, one full `wfctl verify`, every review group run, and the level-2 record accepted by the user |

**Rationale**: Single PR, as the user decided on 2026-12-06 when the L size was
flagged. #880's acceptance asks for a demonstration on wfctl, including that an
interrupted run doesn't report success, and only the whole mechanism can show
that. Splitting the interruption handling into a later PR would ship a
mechanism that can record a false `killed` after a pane restart.

**PR closes**: `Closes #880`

#880 is one package of epic #623, so the PR doesn't close #623.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #880 | T001 - T041 | `[880] Isolated fault and probe runs` | L | the PR for this branch |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so it closes exactly one
issue, the branch's own.

**Obligations**: #880 delivers every `planned` obligation in `test-plan.md`,
O1 - O37. No obligation spans another issue.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | The fixture every integration case builds on |
| 1 | Parallel | T002 ‖ T003 ‖ T004 | Failing tests, committed together |
| 2 | Parallel | T005 ‖ T006 | Pure modules, after their tests |
| 3 | Sequential | T007 → T008 → T009 → T010 | The key, the copy, re-exports, then the Phase 2 gate |
| 4 | Parallel | T011 ‖ T012 ‖ T013 ‖ T014 ‖ T015 | US1 failing tests, one class, committed together |
| 5 | Sequential | T016 → T017 → T018 | US1 code, then its gate |
| 6 | Parallel | T019 ‖ T020 ‖ T021 | US4 failing tests |
| 7 | Sequential | T022 → T023 | US4 code, then its gate |
| 8 | Parallel | T024 ‖ T025 ‖ T026 ‖ T027 ‖ T028 ‖ T029 | US2 failing tests, committed together |
| 9 | Sequential | T030 → T031 | US2 code, then its gate |
| 10 | Sequential | T032 → T033 → T034 | US3 tests, code, then its gate |
| 11 | Parallel | T035 ‖ T036 ‖ T037 | Docs, this repo's `faults` key, release note |
| 12 | Sequential | T038 → T039 → T040 → T041 | C24 and C21 walkthroughs, the #879 comment, the final gate |

**Single-agent order** (recommended): T001 → T041 in ID order.

---

## Agent Fanning Instructions

Single agent recommended. The parallel waves share `tests/test_fault_run.py`
or `wfctl/evidence/_faults.py`, so fanning them out would produce conflicting
edits to one file for little gain. The wave table shows which tasks are
independent in case a later session wants to fan out Wave 1 or Wave 11.
