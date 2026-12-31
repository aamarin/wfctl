# Delivery Plan: Reviews run at least the panel and rubric main asks for (1488)

**Feature**: `1488-review-panel-minimum` | **Date**: 2026-12-31
**Source**: `tasks.md` in this folder (62 tasks)
**Parent issue**: none

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
| --- | --- | --- | --- | --- |
| #1502 | T001 to T062 | About 10 modules and skills under `wfctl/`, their tests, `docs/reference.md`, `AGENTS.md`, `THREAT_MODEL.md`, and the release note | XL | Every merge gate in `tasks.md` passes, both review groups have reviewed the final commit, and the maintainer approves the merge |

**Rationale**: Single PR. `plan.md` decides this, and the size guideline's advice to split doesn't change it:

1. **A partial merge leaves the gap open.** Without the trusted copy, a branch that can't rename a rubric can still edit it. Without the skill changes, reviewers aren't given the saved copy.
2. **The work overlaps.** Most tasks edit `wfctl/cli.py`, `wfctl/_review.py`, or the same test file.

**PR closes**: `Closes #1488` if every agreed criterion is met, or `Part of #1488` if not. `opening-a-change` Step 4 decides.

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
| --- | --- | --- | --- | --- |
| #1488 | T001 to T062 | Reviews run at least the reviewers and rubric main asks for | XL | PR #1502 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and #1488 is already open, so there's no issue to create.

**Obligations**: #1488 carries all 56 `planned` obligations, which are O1 to O58 without O25 and O27. Those two are `reused`, and T024 covers them.

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
| --- | --- | --- | --- |
| 0 | Sequential | T001 | Notes any test that already fails |
| 1 | Sequential | T002 → T005 | The shared test helpers. T005 is the gate |
| 2 | Sequential | T006 → T019 | The minimum panel. The tests are committed failing at T013, and T019 is the gate |
| 3 | Sequential | T020 → T028 | The refusals. The tests are committed failing at T025, and T028 is the gate |
| 4 | Sequential | T029 → T043 | The trusted copy. The tests are committed failing at T036, and T043 is the gate |
| 5 | Sequential | T044 → T047 | The skill and documentation tests, then the panel skill |
| 6 | Parallel | T048 ‖ T049 ‖ T050 | Each edits different files |
| 7 | Sequential | T051 → T053 | The release note and the reinstall. T053 is the gate |
| 8 | Sequential | T054 → T062 | The refactor, coverage, walkthroughs, full checks, and the PR. T061 is the gate |

**Single-agent order** (recommended): T001 to T062, in order.

## Agent Fanning Instructions

Use one agent. Only wave 6 can run in parallel, and its three edits are too small to be worth handing off.
