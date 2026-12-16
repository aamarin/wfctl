# Delivery Plan: Accept several records with one approval (756)

**Feature**: `756-arch-accept-yes` | **Date**: 2026-12-16
**Source**: `/Users/andremarin/Development/wfctl-specs/756-arch-accept-yes/tasks.md` (48 tasks)

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001 - T048 | `wfctl/cli.py`, `wfctl/arch/_records.py`, `wfctl/arch/__init__.py`, `wfctl/agents/skills/testing-strategy/SKILL.md`, `wfctl/agents/skills/testing-strategy/policy-record-template.md`, `docs/reference.md` (modified); `tests/test_arch_accept_many.py`, `changes/756.change.md` (created); ten existing test files (modified); two architecture records and a drawing (already committed) | XL by file count | `wfctl verify` passes, every review group has reviewed the last commit, `main`'s six required checks pass, T048 is done with the user, and the user has accepted both records |

**Rationale**: One PR delivers the feature. Most of the files are tests that replace `--agreed` with `--yes`. The behavior changes in two files, `wfctl/cli.py` and `wfctl/arch/_records.py`, and every user story edits the same function. No smaller part merges well alone. If `--yes` shipped without several names, the next PR would change the command again. If several names shipped without User Story 3, a failed write would leave the user guessing which records were accepted.

**PR closes**: `Closes #756`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #756 | T001 - T048; obligations O1 - O34, O36, O37 (O35 is `reused`) | `[756] Accept several records with one approval, and replace --agreed with --yes` | XL by files, M by logic | the one PR above |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the feature, and the branch's own issue is already open, so this plan creates no issue.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|--------------|
| 0 | sequential, with T003 and T004 parallel | T001 - T005 | Tests cover the agent's accept and the guard before the code moves |
| 1 | sequential | T006 - T008 | The split, with every existing test passing unchanged |
| 2 | parallel tests, then parallel code | T009 - T017 (US2) | T010 and T011, then T014 and T015, change different files |
| 3 | sequential | T018 - T025 (US1) | Edits `wfctl/cli.py` after wave 2 |
| 4 | sequential | T026 - T035 (US3) | Edits the write that wave 3 calls |
| 5 | sequential | T036 - T038 (US4) | Checks what waves 3 and 4 built |
| 6 | T039 and T040 parallel, then sequential | T039 - T047 | Mutation testing needs committed code, and `wfctl verify` runs last |
| 7 | with the user | T048 | Claude Code's prompt, in a default-mode session |
