# Delivery Plan: Test planning before implementation (877)

**Feature**: `877-test-planning` | **Date**: 2026-12-01
**Source**: `/workspaces/wfctl-specs/877-test-planning/tasks.md` (37 tasks)
**Parent issue**: #623

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at the end of implement) | T001 - T037 | `wfctl/agents/skills/test-planning/` (6 created), `wfctl/agents/commands/test-planning.md` (created), 10 wrappers and layer skills (modified), `tests/test_test_planning_skill.py` (created), `changes/877.addition.md` (created), the `test-plan-in-spec-folder` drawing (modified) | L by file count | `uv run pytest -q`, ruff, mypy, `wfctl verify`, and `doctor` green; both proposed records accepted by the maintainer |

**Rationale**: Single PR. The file count reads as L, but 16 of the 20 files are
markdown, and each wrapper section is a short pointer to the one new skill. A
reviewer needs the skill beside the sections that call it to judge either, and
a PR with the sections and no skill, or the skill and no sections, would leave
the pipeline pointing at nothing or the skill unreachable.

**PR closes**: `Closes #877`

#877 isn't the last child of #623, so the PR doesn't close the parent.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #877 | T001 - T037 | `[877] Add risk-based test planning and traceability before implementation` | L (markdown) | the PR above |

**Grouping pattern**: Single issue
**Rationale**: #877 already exists and one PR delivers it, so no issue is created.

**Size flag for the maintainer**: the sizing table puts 8 - 12 files at L and
asks that a split be discussed rather than made. We kept one PR for the reason
above. If you'd rather split it, the clean seam is Phases 1 - 2 (the skill and
its command, which name no wrapper) and Phases 3 - 8 (the wrapper sections and
the walkthrough).

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | Baseline tests pass before any edit |
| 1 | Parallel | T004 ‖ T005, then T006 → T007 → T008 → T009 | T009 gate |
| 2 | Parallel | T010 ‖ T011 ‖ T012 ‖ T013 ‖ T014 ‖ T015, then T016 → T017 → T018 | T018 gate |
| 3 | Parallel | T019 ‖ T023 ‖ T027 ‖ T031 | Each adds its file to T016's list; run T017 after |
| 4 | Sequential | T020 → T021 → T022, T030 | Needs `install-skills` after Waves 1 - 3 |
| 5 | Sequential | T024, T025, T026, T028, T029, T032, T033 | Need T030's plan |
| 6 | Sequential | T034 ‖ T035, then T036 → T037 | Definition of done |

**Single-agent order** (recommended): T001 → T037 in ID order, with T030 run
after T019, T023, T027, and T031, since the walkthrough needs every section
installed.

---

## Agent Fanning Instructions

Single agent recommended. The wrapper sections are short and must agree with
one another and with the skill, and the walkthroughs need one session that has
read all of them.
