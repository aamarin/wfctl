# Delivery Plan: Trace agreed criteria into the test plan and flag stale walkthroughs (1278)

**Feature**: `1278-acceptance-trace` | **Date**: 2026-12-18
**Source**: `tasks.md` in this spec folder (22 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| one PR | T001 - T022 | `wfctl/evidence/_plan_tables.py`, `_coverage.py`, `_walkthrough.py` (created); `_scope.py`, `_pre_open.py`, `wfctl/cli.py` (modified); `test-planning/SKILL.md`, `plan-contract.md`, `pre-open/SKILL.md`, `plan-review.md`, `speckit.analyze.md` (modified); `tests/test_coverage.py`, `tests/test_walkthrough.py` (created), `tests/test_pre_open.py` (modified); `changes/1278.addition.md` (created) | XL (15 files) | `uv run wfctl verify` and the required checks pass |

**Rationale**: We ship one PR because both checks use the same table reader and the same check list in `_pre_open.py`, so two PRs would have to be done in order. At 15 files the plan was flagged for the maintainer, who chose one PR on 2026-12-18.

**PR closes**: `Closes #1278`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1278 | T001 - T022 | `[1278] Coverage and stale walkthrough checks` (O1 - O15, O17 - O20, O23 - O30) | 22 tasks | Closes #1278 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers both checks, so the branch's own issue covers it.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 1 | Sequential | T001 → T002 | The shared table reader comes first |
| 2 | Sequential | T003 → T009 | Failing tests are committed before the code |
| 3 | Sequential | T010 → T013 | Edits `_pre_open.py` after wave 2 |
| 4 | Parallel | T014 ‖ T015 ‖ T016 | Different files |
| 5 | Sequential | T017 → T018 | Walkthroughs run on the installed tree |
| 6 | Sequential | T019, T020, T021 → T022 | If code changes after a walkthrough, run it again |

**Single-agent order** (recommended, to save tokens): T001 → T022 in number order. T018 and T022 run after the last code commit.

---

## Agent Fanning Instructions

One agent does all of it. The only parallel tasks are three small text edits.
