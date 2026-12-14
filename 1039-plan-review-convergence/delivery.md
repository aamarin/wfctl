# Delivery Plan: Plan review converges on a sufficient plan (1039)

**Feature**: `1039-plan-review-convergence` | **Date**: 2026-12-14
**Source**: `/home/pfms/wfctl-specs/1039-plan-review-convergence/tasks.md` (49 tasks)
**Parent issue**: #1039 (epic)

---

## File-touch matrix

| Task | Files |
| --- | --- |
| T001, T002 | read only |
| T003 - T012, T021, T022, T025 - T028, T034, T038, T041 | MODIFY `tests/test_plan_review_skill.py` |
| T013 - T017, T023, T031, T039 | MODIFY `wfctl/agents/commands/plan-review.md` |
| T018, T036 | MODIFY `wfctl/agents/skills/plan-review/references/review-rubric.md` |
| T019 | MODIFY `wfctl/agents/commands/speckit.tasks.md` |
| T029 | MODIFY `wfctl/agents/skills/plan-review/references/report-format.md` |
| T030, T035 | MODIFY `wfctl/agents/skills/plan-review/SKILL.md` |
| T042 | MODIFY `wfctl/agents/skills/plan-review/references/open-source-notes.md` |
| T043 | MODIFY `tests/test_measure_collect.py` |
| T046 | CREATE `changes/1039.change.md` |
| T032, T044, T045, T047 - T049 | read only, apart from the test plan's `Implementation` section in the spec folder |

Nine files change, which is the L band. The four split signals all point to one PR:

1. **File conflict risk.** Every story edits `wfctl/agents/commands/plan-review.md`, and US1's mode table is what US2, US3, and US5 extend. Separate PRs would edit the same sections concurrently.
2. **Reviewability.** A reviewer needs the mode table, the revise steps, and the hand-back together to check that no two rows match one report.
3. **Mergeable increment.** US4 (lens 8) could merge alone. The others leave the command half-routed without US1.
4. **Story independence.** Only US4 is independent, and it's two short edits.

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| this branch's PR | T001 - T049 | the nine files above | L | The maintainer accepted the design (T001), and `uv run wfctl verify` is green with every review group done |

**Rationale**: Single PR. The stories share one command file and its mode table, so splitting them would trade one coherent review for several conflicting ones.

**PR closes**: #1186. The PR references #1039 and doesn't close it, since #1039 is the epic and keeps its other work packages. The maintainer accepted the design on 2026-12-14, and #1186 is the implementation issue the epic's Completion section asks for.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1186 (sub-issue of #1039) | T001-T049 | `[1039] Plan review gives MAJORs a disposition, counts repeats, and requires lens 8` | L | this branch's PR closes #1186 and references #1039. Obligations: every one of O1 to O40 whose disposition is `planned` (O1 - O12, O15 - O19, O21, O22, O24 - O28, O32, O34 - O36, O38 - O40) |

**Grouping pattern**: Single issue
**Rationale**: The feature is one PR, and #1039's epic asks for implementation issues only once the maintainer accepts the consolidated approach, so this plan creates none yet.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | T001 can stop the branch until the maintainer answers |
| 1 | Parallel | T029 ‖ T019 ‖ T042 ‖ T043 | different files, no dependencies |
| 2 | Sequential | T003 → T012 → T013 → T020 | US1. The test file and the command are shared, so in order. T018 runs after T020's tests are written, since it shares the rubric with T036 |
| 3 | Sequential | T021 → T024 | US2 |
| 4 | Sequential | T025 → T028 → T030 → T031 → T033 | US3. T029 ran in wave 1 |
| 5 | Sequential | T034 → T035 → T036 → T037 | US4. T035 after T030 (both edit `SKILL.md`), T036 after T018 (both edit the rubric) |
| 6 | Sequential | T038 → T040 | US5 |
| 7 | Sequential | T041, T044 → T049 | polish and full verification. T045 needs every story done |

**Single-agent order** (recommended):
T001 → T002 → T029 → T019 → T003 – T020 → T021 – T024 → T025 – T033 → T034 – T037 → T038 – T040 → T041 – T049

---

## Agent Fanning Instructions

Single agent recommended. Wave 1 is the only real parallelism, and it's four small edits. Every later wave is serialized on `tests/test_plan_review_skill.py` and `wfctl/agents/commands/plan-review.md`.
