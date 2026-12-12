# Delivery Plan: Skip an unchanged plan review (1065)

**Feature**: `1065-skip-unchanged-review` | **Date**: 2026-12-09
**Source**: `tasks.md` in this feature's spec folder (30 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001-T030 | `wfctl/agents/commands/plan-review.md` (modified), `tests/test_plan_review_skill.py` (modified), `changes/1065.fix.md` (created) | XS | `uv run pytest -q`, `uv run ruff check wfctl/ tests/` and `uv run mypy` pass, the review groups have reviewed HEAD, and the four walkthroughs in `quickstart.md` showed the outcomes their rows give |

**Rationale**: Single PR. All three stories edit the same section of one command file, and the US2 sentence names the `done` rows US1 adds, so no story merges on its own without leaving the mode table inconsistent.

**PR closes**: none. The PR says `Refs #1065`, since #1065 stays open until all five of its findings have a fix or a tracked disposition.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1065 (Issue A) | T001-T030 | `[1065] Skip an unchanged plan review (items 1 and 2)` | XS | Refs only; the PR doesn't close it |

**Grouping pattern**: Single issue
**Rationale**: An XS change in two files gets one issue, and the branch's own issue already exists, so nothing is created.

**Test plan obligations**: O1, O2, O3, O4, O6, O7, O8, O9, O10, O12, O13, O14, all delivered by #1065. O5 and O11 are withdrawn, so no task delivers them.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001, T002 | No open PR edits the two files, and the test file passes on the unchanged tree |
| 1 | Sequential | T003-T008, T016, T019, T020, then T009 | All new tests are in one file, so one agent writes them. T009 commits them with C1-C3, C5, C6 and C13-C15 failing and C16 passing |
| 2 | Sequential | T010-T014, T017, T022 | Each edit goes to `plan-review.md` and is verified by its test |
| 3 | Sequential | T015, T018, T021, T023 | `uv run pytest -q tests/test_plan_review_skill.py` passes |
| 4 | Sequential | T024, T025 | Release note, install, and `doctor` exits 0 |
| 5 | Parallel | T026 ‖ T027 ‖ T028 ‖ T029 | Each walkthrough uses its own scratch copy of the spec folder |
| 6 | Sequential | T030 | Full definition of done passes, and the evidence is recorded |

**Single-agent order** (recommended for this XS feature):
T001 → T002 → T003-T008 → T016 → T019 → T020 → T009 → T010-T014 → T017 → T022 → T015 → T018 → T021 → T023 → T024 → T025 → T026-T029 → T030

---

## Agent Fanning Instructions

Use a single agent for this XS feature. The wave table is here for reference.
