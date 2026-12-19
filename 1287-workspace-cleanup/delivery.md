# Delivery Plan: workspace cleanup (1287)

**Feature**: `1287-workspace-cleanup` | **Date**: 2026-12-18
**Source**: `tasks.md` (33 tasks)
**Parent issue**: [#1287](https://github.com/aamarin/wfctl/issues/1287)

---

## File-Touch Matrix

| File | Tasks | Operation |
|---|---|---|
| `wfctl/session/_cleanup.py` | T009, T021 | CREATE |
| `wfctl/session/__init__.py` | T009, T021 | MODIFY |
| `wfctl/install/_currency.py` | T020 | CREATE |
| `wfctl/install/__init__.py` | T020 | MODIFY |
| `wfctl/cli.py` | T010, T022, T026 | MODIFY |
| `wfctl/agents/skills/wfctl-workspace-cleanup/SKILL.md` | T029 | CREATE |
| `wfctl/agents/commands/wfctl-workspace-cleanup.md` | T029 | CREATE |
| `changes/1287.addition.md` | T030 | CREATE |
| `tests/test_cleanup.py` | T002 - T008, T011, T012, T014 - T019 | CREATE |
| `tests/test_currency.py` | T013 | CREATE |
| `tests/test_worktree_remove.py` | T023 - T025 | MODIFY |
| the existing skill-shipping test | T027, T028 | MODIFY |
| *(none: walkthroughs, coverage, and verify)* | T001, T031 - T033 | none |

**8 source files and 4 test files, so this is L size by file count.** Most of them are small: two new modules, two one-line re-exports, one skill, one command, and one release note.

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001 - T033 | all files above | L (by count), M (by change size) | `wfctl verify` green, the walkthroughs in T032 recorded, and `uv run wfctl doctor` clean |

**Rationale**: one PR, because the four signals point the same way:

1. **File conflict risk.** `wfctl/cli.py` takes the cleanup command (T010, T022) and the hook change (T026). They sequence cleanly in one branch, and splitting them would put two PRs on the same file.
2. **Reviewability.** The skill (T029) only calls the command's two forms, so a reviewer can't judge it without the command. The hook's measurement (T026) is what makes a plain `workmux remove` as safe as the cleanup, which is the issue's main claim.
3. **Mergeable increment.** The listing alone (US1) merges safely, but it delivers nothing the issue asks for, since the issue is about removing worktrees after saving them.
4. **Story independence.** US2 reuses US1's `classify`, and US4 ships US2's command surface. Only US3 stands apart, and it's one function in the hook.

**PR closes**: `Closes #1287`

---

## Issue Grouping Map

| Issue | Tasks | Obligations | Title | Estimate | Closes With |
|-------|-------|-------------|-------|----------|-------------|
| #1287 | T001 - T033 | O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28, O29, O17 | Cleanup skill that saves and removes every merged worktree | 4 - 6 h | PR 1 |

**Grouping pattern**: single issue.
**Rationale**: one PR delivers one capability, and the issue already exists, so nothing is created.

---

## Parallelization Waves

| Wave | Tasks | Notes |
|------|-------|-------|
| 0 | T001 | Check that `workmux remove` doesn't prompt without a terminal; a prompt stops the feature |
| 1 | T002 | Shared fixture |
| 2 | T003 - T008 [P], T023 - T025 [P] | Failing tests for US1 and US3, in different files |
| 3 | T009, T010, T026 | US1 code, then the hook change |
| 4 | T011 - T019 [P] | Failing tests for US2 |
| 5 | T020, T021, T022 | US2 code, in order |
| 6 | T027, T028 [P], then T029 | US4 tests, then the skill |
| 7 | T030 - T033 | Release note, coverage, walkthroughs, full verify |
