# Delivery Plan: Isolate shared state (1212)

**Feature**: `1212-isolate-shared-state` | **Date**: 2026-12-15
**Source**: `tasks.md` (63 tasks)
**Parent issue**: none. #1155 coordinates this with #1207 and #1182.

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(this branch)_ | T001 to T063 | `wfctl/core/_branch_id.py` (created), `wfctl/core/_paths.py`, `wfctl/evidence/`, `wfctl/session/`, `wfctl/_review.py`, `wfctl/_review_gate.py`, `wfctl/_pipeline.py`, `wfctl/_evidence.py`, `wfctl/_contract.py`, `wfctl/cli.py`, three skill files, tests, `docs/reference.md`, `changes/1212.change.md` | XL | #1207 merged first, phase 8 done on top of it, `wfctl verify` green, and the live check passed |

**Rationale**: Single PR, although it touches more files than one PR usually should.
The four boundary signals point the same way:

1. **File conflicts**: every story changes `wfctl/_review.py` or `wfctl/cli.py`.
2. **Reviewability**: whether an approval counts depends on both the folder and the branch ID.
3. **Mergeable increment**: the folders without the old rounds check would let the agent sign off on old rounds alone, and #1212 rules out merging in a state that allows a cap bypass.
4. **Story independence**: only the `wfctl measure` marking could ship alone, and #1212 asks for it in this issue.

The commits follow the phases in `tasks.md`, so a reviewer can read one phase at a time.

**PR closes**: `Closes #1212`, and `Closes #1132` once C4 and C5 pass

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1212 | T001-T063 | `[1212] Isolate shared state` | XL | this branch's PR. Obligations: O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O16, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28, O29, O30, O31, O32, O33, O34, O35, O36, O37, O38, O39, O40, O41, O42, O43, O44 |

**Grouping pattern**: Single issue

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 to T005 | Rebase, baselines, and the shared fixture |
| 1 | Sequential | T006 to T019 | Failing tests first, then T013 as one commit. T019 gates |
| 2 | Sequential | T020 to T037 | T037 gates |
| 3 | Sequential | T038 to T044 | Needs the branch ID from wave 2 |
| 4 | Sequential | T045 to T048 | Could run beside wave 2 in its own worktree |
| 5 | Parallel | T049 → T050 ‖ T051 → T053 ‖ T052 ‖ T054 ‖ T055 | T056 gates |
| 6 | Sequential | T057 to T063 | Waits for #1207 to merge |

A single agent does the work, since most tasks share `_review.py` and `cli.py`.
