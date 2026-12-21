# Delivery Plan: A branch's measurement counts only the reviews it can prove are its own (1038)

**Feature**: `1038-delivery-measurements` | **Date**: 2026-12-21
**Source**: `tasks.md` in the branch's spec folder (52 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(not open yet)_ | T001 - T052 | `wfctl/evidence/_measure/_sources.py`, `_records.py`, `_activity.py`, `_summary.py`, `_render.py`, `wfctl/evidence/_rounds.py`, `wfctl/evidence/_cap_facts.py`, `wfctl/cli.py`, `docs/reference.md`, `changes/1038.fix.md` (all modified); six existing test files | L | The full `wfctl verify` passes, the security and code review groups have reviewed HEAD, and `/pre-open` has nothing left to fix |

**Rationale**: single PR. The user stories share `_summary.py`, and the cost estimate in User Story 3 reads the `kind` and `ownership` fields User Story 1 writes. A PR with only User Story 1 would leave the cost estimate reading a schema 2 summary it doesn't understand, so no subset merges without leaving the feature broken. The size is L by file count. It doesn't get split, because the maintainer scoped this branch as one change on 2026-12-21, with one review panel of 2 Claude and 2 Codex reviewers per group and up to 4 rounds. #1038's other slices are on sibling branches.

**PR closes**: this branch delivers one slice of #1038, and #1038 stays open for the baseline report. So the PR references #1038 and doesn't close it.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1038 (existing) | T001 - T052 | `[1038] A branch's measurement counts only the reviews it can prove are its own` | L | The PR references #1038 rather than closing it, since the baseline report is still open |

**Grouping pattern**: single issue.
**Rationale**: one PR delivers the whole slice, and the branch's own issue already exists, so no issue is created.

**Test plan obligations**: every obligation whose disposition is `planned` goes to this one issue: O1, O2, O4, O5, O6, O7, O10 - O34.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | The baseline run, with no edits |
| 1 | Parallel | T002 ‖ T004 ‖ T005, then T003 | T003 follows T002, its failing test. Gate: T006 |
| 2 | Parallel | T007 - T023 ‖ T033 - T034 ‖ T038 - T041 | Test additions only. Commit User Story 1's tests in T024, and each story's tests before its code |
| 3 | Sequential | T025 → T026 → T027 → T028 → T029 → T030 → T031 | T026 - T029 read T025's marks, and T030 renders what T029 builds. Gate: T032 |
| 4 | Parallel | T035 → T036 ‖ T042 | `_rounds.py` and `cli.py` against `_cap_facts.py`. Gates: T037 and T043 |
| 5 | Parallel | T044 ‖ T045, then T046 | Gate: T047 |
| 6 | Sequential | T048 → T049 → T050 → T051 → T052 | T052 is last |

**Single-agent order** (recommended): T001 → T052 in order.

---

## Agent Fanning Instructions

A single agent is recommended. Most tasks change `_summary.py` or add tests to the same four test files, so parallel agents would conflict on the same files. The wave table shows where a second agent could take User Story 2 (`_rounds.py`, `cli.py`, `tests/test_rounds_measure.py`) or User Story 3 (`_cap_facts.py`, `tests/test_review_cap_facts.py`) without touching User Story 1's files.
