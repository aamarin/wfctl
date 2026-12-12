# Delivery Plan: Test implementation methodology (872)

**Feature**: `872-test-implementation-methodology` | **Date**: 2026-12-04
**Source**: `/home/pfms/wfctl-specs/872-test-implementation-methodology/tasks.md` (28 tasks)
**Parent issue**: #623

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at the end of implement) | T001 - T028 | `test-planning/references/implementing-the-plan.md` (created), `plan-contract.md`, `test-planning/SKILL.md`, two examples, `clean-code/references/tests.md` and `source-map.md`, `design-passes/SKILL.md`, `commands/speckit.implement.md`, `commands/plan-review.md`, `AGENTS.md`, `tests/test_test_planning_skill.py`, `tests/test_clean_code_tests_reference.py` (created), `changes/872.addition.md` (created) | M (markdown) | `uv run pytest -q`, ruff, mypy, `wfctl verify`, and `doctor` green; the level-3 record stays proposed for the maintainer |

**Rationale**: Single PR. The reference, the contract section it fills, and the two routes that point at it only make sense together. Split apart, the routes would point at nothing or the reference would be unreachable.

**PR closes**: `Closes #872`

#872 isn't the last child of #623, so the PR doesn't close the parent.

---

## Issue Grouping Map

| Issue | Tasks | Obligations | Title | Estimate | Closes With |
|-------|-------|-------------|-------|----------|-------------|
| #872 | T001 - T028 | O1 - O24 | `Define the test implementation methodology` | M (markdown) | the PR above |

**Grouping pattern**: Single issue
**Rationale**: #872 already exists and one PR delivers it, so no issue is created. Every `planned` obligation, O1 to O24, goes to this one issue, and none spans two sub-features.

The follow-up issue T027 files is new work for a later change, not a part of this delivery.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | The stub exists before any test reads it |
| 1 | Parallel | T002 ‖ T003 ‖ … ‖ T014, then T015 | Every test fails on an assertion and is committed |
| 2 | Sequential | T016 → T017 → T018 → T019 → T020 | Tests T002 to T013 pass for this group |
| 3 | Parallel | T021 ‖ T022 | T008 passes |
| 4 | Sequential | T023, T024 | T012 passes |
| 5 | Sequential | T025 → T026 → T027 → T028 | Definition of done |

**Single-agent order** (recommended): T001 → T028 in ID order.

---

## Agent Fanning Instructions

Single agent recommended. The reference, the contract, and the two route texts have to agree with one another, and the walkthrough needs one session that has read all of them.
