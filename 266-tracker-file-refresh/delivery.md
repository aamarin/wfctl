# Delivery Plan: The GitHub tracker backend is built into wfctl (266)

**Feature**: `266-tracker-file-refresh` | **Date**: 2026-12-08
**Source**: `tasks.md` in this spec folder (56 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at pre-open) | T001 to T056 | `wfctl/tracker/_tracker.py`, `wfctl/tracker/__init__.py`, `wfctl/tracker/backends/github/*` (moved from `wfctl/agents/trackers/`), `wfctl/cli.py`, `MANIFEST.in`, `.github/scripts/check_wheel_contents.py`, `.github/workflows/ci.yml`, `tests/conftest.py`, nine test files, four skill files under `wfctl/agents/skills/`, `.workmux.yaml`, `AGENTS.md`, `docs/reference.md`, `changes/266.change.md` (all modified, except the release note, which is created) | XL by file count | The six required checks pass and every review group has reviewed HEAD |

**Rationale**: single PR. design.md's MVP Scope settled this at brainstorm: the move without the retirement step leaves stale copies in every upgraded repository, and the retirement step without the move removes files the backend still needs. So signal 3 (mergeable increment) says no subset can merge alone. Most of the file count is tests and text that change with the code they describe, and the logic is concentrated in `cli.py` and `_tracker.py`.

**PR closes**: `Closes #266`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #266 | T001 to T056; obligations O1, O2, O4 to O29 | `A tracker backend file that changes in place still reaches only the worktree that ran --tracker` | L | the PR from `266-tracker-file-refresh` |

**Grouping pattern**: single issue
**Rationale**: the feature ships as one PR, so it closes the one issue the branch already names, and there's nothing to create. Every `planned` obligation in `test-plan.md` belongs to #266. O3 is `reused`, so it needs no task.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Parallel | T001 ‖ T002 | T003 |
| 1 | Sequential | T004 → T005 | T006 |
| 2 | Parallel | T007 to T018 (tests, committed failing) | the new tests fail for the stated reason |
| 3 | Sequential | T019 + T024 (one commit) → T020 → T021 → T022 → T023 → T025 | T026 |
| 4 | Parallel | US2 tests T027 to T034 ‖ US4 tests T045 to T048 | the new tests fail for the stated reason |
| 5 | Parallel | T035 → T036 → T037 → T038 → T039 ‖ T049 | T040, T050 |
| 6 | Sequential | T041, T042 (failing) → T043 | T044 |
| 7 | Parallel | T051 ‖ T052 | none |
| 8 | Sequential | T053 → T054 → T055 → T056 | T056 is the merge gate |

**Single-agent order** (recommended): T001 → T056 in task order, with T024 committed together with T019.

---

## Agent Fanning Instructions

Single agent recommended. Most tasks edit `wfctl/cli.py`, `tests/test_install_skills.py`, or `tests/test_tracker.py`, so parallel agents would collide on the same files. The one clean split is US4 (`github-board.sh` and `tests/test_github_tracker_scripts.py`), which touches neither, and it's small enough that fanning it out saves little.
