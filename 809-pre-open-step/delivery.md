# Delivery Plan: Pre-open checks step (809)

**Feature**: `809-pre-open-step` | **Date**: 2026-11-30
**Source**: `specs/809-pre-open-step/tasks.md` (32 tasks)
**Parent issue**: #815

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at the end of this branch) | T001 - T032 | `wfctl/evidence/_pre_open.py` (created), `wfctl/evidence/__init__.py`, `wfctl/_record_gate.py`, `wfctl/_evidence.py`, `wfctl/_pipeline.py`, `wfctl/_declared.py`, `wfctl/_stall.py`, `wfctl/cli.py` (modified), `wfctl/agents/commands/pre-open.md` (created), `wfctl/agents/skills/opening-a-change/SKILL.md`, `wfctl/agents/skills/speckit-orchestrate/SKILL.md`, `README.md`, `AGENTS.md`, `docs/reference.md` (modified), `tests/test_pre_open.py` (created), seven test files and the payload snapshot (modified), `changes/809.addition.md` (created) | M | The six required checks green, every review group run, and the user accepting the two proposed records |

**Rationale**: Single PR. The step row, its reader, the command, and the
record-check split depend on each other, and a step without staleness or the
attended stop would read done on the wrong branch.

**PR closes**: `Closes #809`

#815 has two more sub-issues (#810, #811), so this PR doesn't close the epic.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #809 | T001 - T032 | `[809] Add a pre-open checks step between the review rounds and opening a PR` | M | this branch's PR |

**Grouping pattern**: Single issue
**Rationale**: one PR closes exactly one issue, and the issue already exists.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | no dependencies |
| 1 | Parallel | T002 ‖ T003 ‖ T006 | failing tests only |
| 2 | Sequential | T004 → T005 → T007 | T005 imports `Problem` |
| 3 | Parallel | T008 ‖ T009 ‖ T010 | failing tests only |
| 4 | Sequential | T011 → T012 → T013 → T014 → T015 → T016 → T017 | the reader needs `assess()`; the command needs `run_checks` |
| 5 | Parallel | T018/T019 ‖ T020/T021 ‖ T022/T023 ‖ T024 | each pair edits `assess()` or the command; run sequentially with one agent |
| 6 | Sequential | T025 → T026 → T028 → T030 → T029 → T027 → T031 → T032 | full suite before the counts and the exercise |

**Single-agent order** (recommended): T001 → T032 in ID order, with T030
before T029.

---

## Agent Fanning Instructions

Single agent recommended. Waves 1, 3, and 5 touch shared files (`tests/test_pre_open.py`, `_pre_open.py`, `cli.py`), so fanning out would mostly produce merge conflicts.
