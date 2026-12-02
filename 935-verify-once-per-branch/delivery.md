# Delivery Plan: Run the full test suite once per branch (935)

**Feature**: `935-verify-once-per-branch` | **Date**: 2026-12-02
**Source**: `tasks.md` in this folder (49 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| TBD | T001 - T049 | `wfctl/_verify.py`, `wfctl/_evidence.py`, `wfctl/_pipeline.py`, `wfctl/cli.py`, `wfctl/evidence/_timings.py` (modified); `wfctl/agents/commands/full-verify.md` (created); `wfctl/agents/commands/speckit.implement.md`, `wfctl/agents/skills/pre-open/SKILL.md`, `wfctl/agents/skills/opening-a-change/SKILL.md`, `wfctl/agents/skills/fanning-out-code-review/SKILL.md` (modified); `.github/scripts/changed_tests.py` (created); `wfctl.json` (modified); `changes/935.addition.md` (created); `tests/test_verify_light_records.py`, `tests/test_full_verify_pass.py`, `tests/test_changed_tests.py` (created); `tests/test_verify.py`, `tests/test_status_facts.py`, `tests/test_timings.py`, `tests/test_shape.py`, `tests/test_change_config.py`, `tests/test_pipeline_commands.py`, `tests/test_pipeline_needs_person.py` (modified) | L | `wfctl verify` green, the `review` groups have reviewed HEAD, and the user has accepted `light-verify-between-review-rounds` and `open-pr-ends-local-full-verify` |

**Rationale**: Single PR. The file count reads as XL, but the stories can't merge apart: US1 alone lets a branch reach a PR on light runs with no full run, which is the risk US2's `full-verify` substep closes. US3 and the timings split read the same records, and US5 is what makes the light list useful in this repository. So no subset is a safe increment. The 13 non-test files each change a few functions, and the phases land as separate commits for review.

**PR closes**: `Closes #935`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #935 | T001 - T049 | `Run the full test suite once per branch, not every review round` | L | this branch's PR |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so one issue tracks it, and #935 already exists.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | Baseline failures recorded before any edit |
| 1 | Sequential | T003 ‖ T004 → T005 → T006 → T007 | Phase 2; `uv run pytest -q tests/test_verify.py` passes |
| 2 | Parallel | T008 - T012 ‖ T039 ‖ T041 | Tests only; the timings and script tests touch other files |
| 3 | Sequential | T013 → T014 → T015 | US4; T040 and T042 can run beside it, in other files |
| 4 | Sequential | T016 - T019 → T020 → T021 → T022 → T023 | US1; shares `perform` and `_evidence.py` with US4 and US2 |
| 5 | Sequential | T024 - T028 → T029 → T030 → T031 → T032 → T033 | US2; checkpoint includes the payload snapshot test |
| 6 | Sequential | T034 - T036 → T037 → T038 | US3 |
| 7 | Sequential | T043 | `wfctl.json`'s `verify_light`, once US4's validation exists |
| 8 | Parallel | T044 ‖ T045 | Skill and command text in different files |
| 9 | Sequential | T046 → T047 → T048 → T049 | Definition of done, install check, SC-002, SC-001 |

**Single-agent order** (recommended):
T001 → T049 in task order, with T039 - T042 done at any point after T007.

---

## Agent Fanning Instructions

Single agent recommended. US1, US2, and US3 all edit `wfctl/_evidence.py` and `wfctl/cli.py` in sequence, so parallel agents would conflict there. The only independent work is the timings split (T039 - T040) and `changed_tests.py` (T041 - T042), which take a few minutes each and don't justify a second agent's context.
