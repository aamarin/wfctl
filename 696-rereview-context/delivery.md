# Delivery Plan: A brief of earlier review rounds for later reviewers (696)

**Feature**: `696-rereview-context` | **Date**: 2026-12-14
**Source**: `tasks.md` in this spec folder (41 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(opens at pre-open)_ | T001 - T041 | `wfctl/evidence/_brief.py` (created), `wfctl/_review.py` (modified), `wfctl/cli.py` (modified), `wfctl/agents/skills/fanning-out-code-review/SKILL.md` (modified), `docs/reference.md` (modified), `changes/696.addition.md` (created), `tests/test_brief.py` (created), `tests/test_review.py`, `tests/test_review_cli.py`, `tests/test_review_fanout_skill.py` (modified) | L by file count, M by source | The six required checks green, and every review group has reviewed the head |

**Rationale**: Single PR. The file count is 10, which the size table flags as L, but four of those files are tests and two are a note and one docs sentence, so the source change is four files. The stories don't split cleanly either. User Story 2 extends the same builder and the same `start` call that User Story 1 adds, and User Story 3's bullet points at a file only User Story 1 writes. A split would leave the first PR's reviewer judging a builder whose findings half arrives later. The size flag would normally go to the user for a decision, but under auto-approve it's recorded here instead, and the maintainer can still ask for a split at the PR.

**PR closes**: `Closes #696`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #696 | T001 - T041 | `[696] A brief of earlier review rounds for later reviewers` | M | Closes #696 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, so the branch's own issue covers it and no issue is created.

**Obligations**: #696 delivers every `planned` obligation in `test-plan.md`: O1 to O13 and O15 to O24. O14 is `escalated` (E1, #1159's record format) and has no task to deliver it.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 → T004 | Types and the lenient reader that every story imports |
| 1 | Parallel | T005 ‖ T006 ‖ T007 ‖ T008 ‖ T009, and T035 ‖ T036 | Builder tests in `tests/test_brief.py`. The skill tests touch other files |
| 2 | Sequential | T010 → T019, then T020 → T021 | `tests/test_review.py` is one file, and `start` follows the builder |
| 3 | Sequential | T022 → T023 → T024 → T025 | CLI line, docs, US1 gate |
| 4 | Parallel | T026 ‖ T027 ‖ T028, then T029 → T031 | Findings tests |
| 5 | Sequential | T032 → T033 → T034 | Findings code and the US2 gate |
| 6 | Sequential | T037 → T038 → T039 | Skill edit, walkthrough, US3 gate |
| 7 | Sequential | T040 → T041 | Full verify, check config, doctor |

**Single-agent order** (recommended): T001 → T041 in order.

---

## Agent Fanning Instructions

A single agent is recommended. The parallel waves are test files a few minutes each, and fanning them out would cost more context than it saves. The wave table is here for reference.
