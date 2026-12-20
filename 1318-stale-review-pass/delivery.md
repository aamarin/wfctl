# Delivery Plan: A PR merges only on a review judged by `main`'s current rules (1318)

**Feature**: `1318-stale-review-pass` | **Date**: 2026-12-20
**Source**: `tasks.md` in this spec folder (23 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| one | T001 - T023 | `wfctl/_review.py`, `wfctl/cli.py`, `.github/workflows/review.yml`, `.github/rulesets/main.json`, `docs/reference.md`, `AGENTS.md`, `changes/1318.change.md`, three test files (modified except the note) | L by file count (10), small by change | #1309 merged and merged into the branch, checks and reviews pass |

**Rationale**: Single PR. A reviewer needs the check, the workflow, the ruleset, and the docs together to judge the gate, and no part is a complete gate alone.

**PR closes**: no closing keyword. The PR references #1318, which stays open until the user confirms the live configuration and enforcement.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1318 | T001 - T023 | A passing review check outlives a change to its rules (O1, O2, O3, O4, O5, O6, O8, O9, O11, O12, O13, O14, O15, O16, O17, O18) | one PR | The user, after checking the live gate |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 1 | Sequential | T001 → T007 | Failing tests committed before the code |
| 2 | Sequential | T008 → T009, then T010 → T012 | Sandbox runs need wave 1's code |
| 3 | Sequential | T013 → T014 | No dependencies |
| 4 | Sequential | T015 → T019 | Waits for PR #1309 to merge |
| 5 | Sequential | T020 → T023 | Final verify last |

**Single-agent order**: T001 → T023 in number order. While #1309 is open, stop before T015.

---

## Agent Fanning Instructions

Single agent. The code tasks share `tests/test_review_cli.py` and are small.
