# Delivery Plan: The session restart runs the command it sends, or says why it can't (1107)

**Feature**: `1107-restart-send-misfire` | **Date**: 2026-12-09
**Source**: `tasks.md` in this folder (23 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 to T023 | `wfctl/session/_session.py`, `wfctl/session/__init__.py`, `wfctl/session/_restart.py`, `wfctl/session/_restart_send.py`, `wfctl/cli.py`, `docs/reference.md`, `changes/1107.fix.md` (all modified or created), and four test files | S | the six required checks pass and every review group has reviewed HEAD |

**Rationale**: Single PR. The three user stories edit the same two modules, `_restart.py` and `_restart_send.py`, and User Story 1 is under 200 changed lines, so splitting would add review rounds without making any one of them smaller.

**PR closes**: `Closes #1107` if T018 finds a delivery that passes, otherwise `Refs #1107` with the follow-up issue named (spec Clarifications).

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1107 (existing) | T001 to T023 | `[1107] The restart hook's typed command can arrive as a different slash command` | S | this branch's PR |

**Grouping pattern**: Single issue
**Rationale**: one PR delivers the whole feature, and the branch's own issue already exists.

**Obligations**: #1107 carries every `planned` obligation in `test-plan.md`: O1 to O11 and O13 to O19. O12 is `reused`.

---

## Parallelization Waves

| Wave | Tasks | Notes |
|------|-------|-------|
| 1 | T001, T002, T018 | The release note, the predicate's failing tests, and the real-pane walkthrough don't touch the same files |
| 2 | T003 | Needs T002 |
| 3 | T004 to T011, T016 | Failing tests, drafted together in their test files |
| 4 | T012 to T014, T017 | Code for User Stories 1 and 3, one after the other since both edit `message` |
| 5 | T015, T019, T020 | C9 needs User Story 1 in place. C7 and the sender need T018's delivery |
| 6 | T021 to T023 | Polish and the gap analysis |
