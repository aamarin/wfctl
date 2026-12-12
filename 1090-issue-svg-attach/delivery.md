# Delivery Plan: An issue or PR filed through wfctl can carry a new SVG drawing (1090)

**Feature**: `1090-issue-svg-attach` | **Date**: 2026-12-09
**Source**: `tasks.md` (29 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(this branch's PR)_ | T001 - T029 | `wfctl/tracker/_attach.py` (created), `wfctl/tracker/_tracker.py`, `wfctl/tracker/__init__.py`, `wfctl/tracker/backends/github/github.json`, `wfctl/cli.py`, `wfctl/agents/skills/writing-an-issue/`, `wfctl/agents/skills/scaffold-tracker/` (modified), `tests/test_tracker_attach.py` (created), `tests/test_github_tracker_scripts.py`, `tests/test_skill_cross_references.py` (modified), `changes/1090.addition.md` (created) | M | the definition of done passes, the review groups have reviewed HEAD, and C1 and C16 ran on GitHub |

**Rationale**: single PR. The checks, the verb, and the CLI wiring share `_attach.py` and `cli.py`, and the issue and PR sides are the same code path with a different config section.

**PR closes**: `Closes #1090`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1090 | T001 - T029 | `[1090] An issue or PR filed through wfctl can carry a new SVG drawing` | M | Closes #1090. Obligations: O1 - O30 (every `planned` obligation in `test-plan.md`) |

**Grouping pattern**: Single issue
**Rationale**: an M feature that one PR delivers.

The line in `opening-a-change` that tells the agent to attach a PR drawing isn't in this map, because it has no task here. It waits for #1109, which rewrites that skill, and is filed as its own issue, named below.

### Follow-up filed outside this map

| Issue | What it covers |
|-------|----------------|
| #1116 | `opening-a-change` tells the agent to run `wfctl change attach` for a new drawing after the PR opens, once #1109 merges |

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | no dependencies |
| 1 | Parallel | T002 ‖ T004 ‖ T006 ‖ T008 | failing tests first |
| 2 | Sequential | T003 → T005 → T007 → T009 | each makes its wave 1 test pass |
| 3 | Parallel | T010 ‖ T012 ‖ T013 ‖ T014 | US1 tests |
| 4 | Sequential | T011 → T015 → T016 | T016 needs the maintainer's yes |
| 5 | Sequential | T017 → T018 | US2 |
| 6 | Sequential | T019 → T020 | US3; T021 runs after the PR opens |
| 7 | Parallel | T022 → T023 ‖ T024 → T025 | skills |
| 8 | Sequential | T026 → T027 → T028 → T029 | install, gap analysis, PR body, definition of done |

**Single-agent order** (recommended for an M feature): T001 → T029 in ID order, with T021 after the PR opens.
