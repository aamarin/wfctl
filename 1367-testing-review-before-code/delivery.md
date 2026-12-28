# Delivery Plan: Implementation waits for a testing review (1367)

**Feature**: `1367-testing-review-before-code` | **Date**: 2026-12-28
**Source**: `tasks.md` in this folder (32 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001-T032 | `wfctl/_evidence.py`, `wfctl/_pipeline.py`, `wfctl/_stall.py`, `wfctl/cli.py` (modified); `wfctl/agents/commands/testing-review.md` (created); `speckit.implement.md`, `plan-review.md`, `testing-review/SKILL.md`, `plan-contract.md` (modified); `tests/test_testing_review_hold.py` (created); `tests/test_testing_review_skill.py`, `tests/test_status_checks.py`, `tests/asking_inventory.toml` (modified); `docs/reference.md` (modified); `changes/1367.change.md` (created); two records already committed | L | The maintainer has accepted the amended `pre-code-testing-review` record, every review group has reviewed HEAD, the full `wfctl verify` and the pre-open checks pass, and the maintainer approves the merge |

**Rationale**: Single PR. The size calls for a split to be considered, and no split leaves `main` working. The hold without the command sends the agent to something it can't run. The command without the hold leaves the skipped review in place. The instructions without either contradict what `wfctl status` reports. The reviewed plan decided on one PR for the same reason. Most of the 15 files are small text edits, and the Python change is in four files.

**PR closes**: `Closes #1367`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1367 | T001-T032 | Implement stops on an unreviewed test plan when the plan review has an exception | L | PR 1 |

**Grouping pattern**: Single issue
**Rationale**: One PR closes one issue, and #1367 already exists, so nothing has to be created.
**Test plan obligations**: #1367 carries every `planned` one: O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O16, O17, O21, O22, O23, O24, O25, O18, O19, O20, O27, O28, O29.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | Baseline, with one known failing test |
| 1 | Sequential | T002 → T003 → T004 | The command ships before wfctl names it |
| 2 | Sequential | T005 → T006 → T007 → T008 → T009 → T010 → T011 | Failing tests, mostly in one file |
| 3 | Sequential | T012 → T013 → T014 → T015 → T016 → T017 | Each edit builds on the one before |
| 4 | Sequential | T018 → T019 → T020 → T021 → T022 | Shares a test file with wave 5 |
| 5 | Parallel after T023 | T023, then T024 ‖ T025 ‖ T026 ‖ T028, then T027 | Four different files |
| 6 | Sequential | T029 → T030 → T031 → T032 | Walkthroughs run on the final code, and T030 and T031 ask the maintainer first |

**Single-agent order** (recommended): T001 through T032 in order.

---

## Agent Fanning Instructions

One agent does this work. Only wave 5 has independent files, and each edit there is a few lines, so starting more agents would cost more than it saves.
