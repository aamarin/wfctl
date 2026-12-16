# Delivery Plan: Review rounds per delivery (1207)

**Feature**: `1207-review-rounds-per-delivery` | **Date**: 2026-12-15
**Source**: `tasks.md` (80 tasks)
**Parent issue**: none. #1155 coordinates this issue with others

This ships as one PR that closes #1207. It's a large PR, with about 24 files, and the
maintainer can ask for the split described under "Size".

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| Not open yet | T001 - T080 | `wfctl/evidence/_deliveries.py` (created), 12 files under `wfctl/` (modified), 8 test files (2 created), 4 documents (modified), `changes/1207.change.md` (created), and the records already on the branch | XL | Phase 7 is done, `uv run wfctl verify` passes, and both review groups cover the newest commit |

**Rationale**: Single PR. The local count and GitHub's recount have to change together.
If the local part merged first, GitHub would count every delivery's rounds together and
could accept the agent's sign-off before a new delivery used its own. #1207 says no PR
can merge in a state that permits a way around the cap.

**PR closes**: `Closes #1207`

### The four signals

| Signal | Answer | Why |
|---|---|---|
| File conflict risk | Keep together | Four of the six stories edit `wfctl/cli.py`, and they run in order |
| Reviewability | Keep together | A reviewer has to compare the local count with GitHub's |
| Mergeable increment | Mostly no | Phases 2, 3, 5, and 6 aren't safe on `main` without Phase 7 |
| Story independence | Two exceptions | The guard (Phase 4) and the measurement (Phase 8) could each stand alone |

### Size

The sizing guide flags a change of more than 12 files for the maintainer. If they prefer
a smaller PR, two parts can move out safely:

1. The guard, T028 - T034, could merge first. It would cover a command that doesn't exist
   yet.
2. The measurement, T068 - T071, could merge last, since reviews work without it.

Together they're 11 of the 80 tasks, so the main PR would stay almost the same size and
each split would add a review. That's why this plan keeps one PR.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Obligations | Closes With |
|-------|-------|-------|----------|-------------|-------------|
| #1207 | T001 - T080 | Review rounds are counted per delivery, not per issue | XL | O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O16, O17, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28, O29, O30, O31, O32, O33, O34, O35, O36, O37, O38, O39, O40, O41, O42, O43, O44, O45, O46, O47, O48, O49, O50, O51, O52, O53, O54, O55, O56, O57, O58, O59, O60, O61, O62 | Closes #1207 |

**Grouping pattern**: Single issue
**Rationale**: One PR closes one issue, and #1207 is already open, so there's nothing to create.

All 62 planned obligations in `test-plan.md` belong to #1207.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | Both checks under "Before the first task" in `tasks.md` come first |
| 1 | Sequential | T002 - T015 | T015 passes |
| 2 | Sequential | T016 - T027 | T027 passes |
| 3 | Sequential | T028 - T034 | T034 passes. T029 and T030 can run beside T028 |
| 4 | Sequential | T035 - T044 | Needs waves 2 and 3. T044 passes |
| 5 | Sequential | T045 - T055 | T055 passes |
| 6 | Sequential | T056 - T067 | T067 passes |
| 7 | Sequential | T068 - T071 | T071 passes |
| 8 | Parallel | T072 ‖ T073 ‖ T074 ‖ T075 | They edit different files |
| 9 | Sequential | T076 → T077 → T078 → T079 → T080 | T080 runs once, on committed code |

**Single-agent order** (recommended): T001 through T080, in order.

---

## Agent Fanning Instructions

One agent does the work. Wave 3 could run beside waves 1 and 2, and wave 7 beside wave 6,
but each is 7 tasks or fewer. Every phase also commits its failing tests before its code,
which is harder to keep in order with two agents on one branch.
