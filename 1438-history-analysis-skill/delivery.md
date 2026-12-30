# Delivery Plan: Personal coding profile from Git history (1438)

**Feature**: `1438-history-analysis-skill` | **Date**: 2026-12-30
**Source**: `tasks.md` (37 tasks)
**Parent issue**: #1302

---

## PR Decomposition

| PR | Tasks | Files touched | Size | Merge condition |
|----|-------|--------------|------|----------------|
| One, not opened yet | T001 to T037 | `history_analysis/SKILL.md` (created), `history_analysis/README.md` (created), `tests/history_analysis_example.py` (created), `tests/test_history_analysis.py` (created), `changes/1438.addition.md` (created) | S | `uv run wfctl verify` passes, every review group has reviewed the last commit, and the maintainer approves the merge |

**Rationale**: Single PR. The instructions, the made-up history, and the tests check each other, so a reviewer needs all of them together. The branch also carries the two architecture records and the research that are already committed.

**PR closes**: `Closes #1438` once the runs show all five criteria. If it opens before then, it says `Part of #1438`.

---

## Issue Grouping Map

| Issue | Tasks | Title | Obligations | Closes With |
|-------|-------|-------|-------------|-------------|
| #1438 | T001 to T037 | Scan Git repositories and generate a personal coding profile | O82 to O118 | The one PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and #1438 already exists, so no issue is created.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate or notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | ruff and mypy pass |
| 1 | Sequential | T003 → T004 → T005 | Both tests are committed failing |
| 2 | Sequential | T006 → T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 → T015 | C114 passes. Most of these change one file |
| 3 | Sequential | T016 → T017 → T018 | C115 passes |
| 4 | Parallel | (T019 → T020 → T021) ‖ T022 ‖ T035 | They change different files |
| 5 | Sequential | T023 → T024 | T023 changes the usage guide after T020 |
| 6 | Sequential | T025 → T026 → T027 → T028 | Everything a paid session needs is ready |
| 7 | Sequential | T029 → T030 → T031 → T032 → T033 → T034 | T029, T031, T033, and T034 are paid. Each waits for the maintainer's approval |
| 8 | Sequential | T036 → T037 | `uv run wfctl verify` passes |

**Single-agent order**: T001 to T022 in order, then T035, T023 to T034, T036, and T037.

---

## Agent Fanning Instructions

We recommend a single agent, since the feature is small and most tasks share three files. T028 is the exception. It needs someone who didn't write the made-up history, such as a reviewer with a fresh context.

---

Implementation hasn't been authorized. It starts when the maintainer says yes.
