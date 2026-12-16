# Delivery Plan: Acceptance-driven scope (1183)

**Feature**: `1183-acceptance-driven-scope` | **Date**: 2026-12-15
**Source**: `tasks.md` (77 tasks)
**Parent issue**: none. #1155 coordinates this work with the other workflow changes.

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(this branch)_ | T001 to T079 | `wfctl/evidence/_scope.py` (created), `wfctl/evidence/_pre_open.py`, `wfctl/evidence/__init__.py`, `wfctl/session/_session_report.py`, `wfctl/cli.py`, the skill and command files in `contracts/readers-and-callers.md`, tests, `docs/reference.md`, `changes/1183.addition.md` | XL | The maintainer has accepted `agreed-scope-kept-with-specs`, every walkthrough has run, `wfctl verify` is green, and the reviews are done |

**Rationale**: Single PR, although it touches more files than one PR usually should.
The four boundary signals point the same way:

1. **File conflicts**: US1, US2, and US4 all edit `_scope.py` and `cli.py`, and US1, US3, and US4 all edit `resolving-engineering-findings`.
2. **Reviewability**: a reviewer has to read the scope states beside the skill text that says what to do in each one.
3. **Mergeable increment**: the command without the skills would record a scope that no step checks. The skills without the command would tell the agent to run something that doesn't exist.
4. **Story independence**: only the session notice (US5) could ship alone, and it's one small reader.

The commits follow the phases in `tasks.md`, so a reviewer can read one phase at a time. The maintainer can still ask for a split before the PR opens.

**PR closes**: `Closes #1183`

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1183 | T001-T079 | `[1183] Assess scope changes before expanding active development` | XL | this branch's PR. Obligations: O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O16, O17, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28, O29, O30, O31, O32, O33, O34, O35, O36, O37, O38, O39, O40, O41, O42, O43, O44, O45, O46, O47, O48, O49, O50, O51, O52, O53, O54, O55, O56, O57, O58, O59, O60 |

**Grouping pattern**: Single issue

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 to T004 | Baseline, the fake tracker, and the walkthrough repository |
| 1 | Sequential | T005 to T014 | Failing tests first, then `_scope.py` and two commands. T014 gates |
| 2 | Sequential | T015 to T030 | T017 can run beside T015 and T016, and T024 beside T022 and T023. T026 runs before any later wave. T030 gates |
| 3 | Sequential | T031 to T036 | Completes the `record` command. T036 gates |
| 4 | Sequential | T037 to T040 | T040 gates |
| 5 | Sequential | T041 to T049 | Edits the same skill as wave 4. T042 can run beside T041. T049 gates |
| 6 | Sequential | T050 to T053 | Could run beside waves 4 and 5 in its own worktree. T053 gates |
| 7 | Sequential | T065 to T079 | Edits the same skill as waves 4 and 5. T076 gates |
| 8 | Sequential | T054 to T062 | T054 and T055 can run together. T057 merges `main` before the first review. T062 gates |

Until #1182 (PR #1225) merges, only the command track in `tasks.md` runs, under "What can start now". T063 and T064 come before any skill edit.

A single agent does the work, since most tasks share `_scope.py`, `cli.py`, or one skill file.
