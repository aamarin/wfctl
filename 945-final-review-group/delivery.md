# Delivery Plan: A first review group runs once, before the others (945)

**Feature**: `945-final-review-group` | **Date**: 2026-12-03
**Source**: `specs/945-final-review-group/tasks.md` (43 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 - T043 | `wfctl/_review_config.py`, `wfctl/_review.py`, `wfctl/_review_notes.py`, `wfctl/cli.py`, `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, `wfctl/agents/skills/opening-a-change/SKILL.md`, `AGENTS.md`, `docs/reference.md`, `changes/945.addition.md` (created), and the five `tests/test_review*.py` files (all modified unless noted) | L | `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl verify` green; every review group has reviewed HEAD |

**Rationale**: Single PR. The size is L by file count, nine production files plus their five test files, so it was flagged for the user. A split fails two of the four signals. A reviewer needs the rule (US1), the order and the sign-off (US2), and the trunk-only flag and config checks (US3, US4) together to check the threat model in `first-review-group-sign-off.md`. And merging US1 alone ships a first group nothing enforces the order of, and that no one can sign off alone, which leaves a branch blocked when CodeRabbit can't run.

**PR closes**: `Closes #945`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #945 | T001 - T043 | `[945] A final review group runs after the others approve` | L | the PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so the branch's own issue is the only one, and it already exists.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | baseline green |
| 1 | Sequential | T002 → T003 → T004 → T005 | `Group.first` and run order; every story reads it |
| 2 | Parallel | T006 ‖ T007 ‖ T008 ‖ T009 ‖ T027 ‖ T028 ‖ T032 | failing tests, five files |
| 3 | Sequential | T010 → T011 → T012, then T029 → T030 → T031, then T033 → T034 | three edits share `cli.py` and `_review_config.py`, so one agent |
| 4 | Parallel | T013 ‖ T014 ‖ T017 ‖ T018 ‖ T019 ‖ T020 | failing tests for US2 |
| 5 | Sequential | T015 → T016 → T021 → T022 → T023 → T024 → T025 → T026 | `start()` asks `unreviewed`, and `--group` builds on the third coverage value |
| 6 | Parallel | T035 ‖ T036 ‖ T037 ‖ T038 ‖ T039 | docs, five files |
| 7 | Sequential | T040 → T041 → T042 → T043 | release note, install, quickstart, definition of done |

**Single-agent order** (recommended):
T001 → T002 - T005 → T006 - T012 → T013 - T026 → T027 - T031 → T032 - T034 → T035 - T043

---

## Agent Fanning Instructions

Single agent recommended. Every production change lands in the same four modules, and `testing-policy` has each failing test committed before its code, so parallel agents would contend for `cli.py` and `_review.py` and interleave test-first commits. The wave table above shows where test-writing could fan out if the run needs it.
