# Implementation Plan: Files listed through a variable pass the worktree guard

**Branch**: `1499-variable-file-paths` | **Date**: 2026-12-30 | **Spec**: `spec.md`
**Input**: Feature specification from `spec.md`, and the proposed record `docs/architecture/guard-skips-fixed-file-paths.md`, which replaces `guard-reads-fixed-file-names.md` once the user accepts it

## Summary

An agent can list three files through a variable, and the worktree guard no longer mistakes the paths for a person-only command. The change narrows one condition in the guard's check. A path that starts with a plain variable and ends in a fixed file name can't be the word that runs wfctl, so the condition skips it. If something else in the command could change what the path runs, such as a substitution, a shell, or a redirect, the guard keeps today's answer. Everything the user hasn't agreed to give up stays refused.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none added. The change uses `re` from the standard library.
**Storage**: N/A
**Testing**: `pytest`, through the hook function `wfctl.guard._hook.worktree_guard`, plus a measurement script that stays outside the repository
**Target Platform**: Linux and macOS, wherever Claude Code or Bob Shell runs the hook
**Project Type**: CLI
**Performance Goals**: the guard reads a 20,000-word command in under 2 seconds of CPU time, as an existing test requires
**Constraints**: one condition changes, and no other shell reading is added. The guard reads only the command's text.
**Scale/Scope**: one function in `wfctl/_review_gate.py`, one new helper beside `_names_wfctl`, tests, and a release note

## Constitution Check

This repository has no constitution. The gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: `wfctl verify`, the tests in `test-plan.md`, and the before and after measurement.
- [x] Complexity is justified: no abstraction, infrastructure, or dependency is added. The change is one helper and a longer condition that reads values the function already has.
- [x] Ownership is stated: the guard decides from the command's text whether a word could run wfctl. The agent sets the variable's value and can change it, so the guard doesn't rely on that value. The user decides which forms the guard gives up.
- [x] The threat model comes before the code (`security-change-needs-threat-model.md`). It's in `guard-skips-fixed-file-paths.md`, and step 1 of "Order of work" holds every test and code commit until the user accepts that record.
- [x] A failing test is committed before the code (`testing-policy.md`).
- [x] No import crosses a context: the change adds none.

## Project Structure

### Documentation (this feature)

```text
1499-variable-file-paths/
├── agreed-scope.md
├── design.md
├── spec.md
├── research.md
├── plan.md
├── test-plan.md
├── checklists/requirements.md
├── scans/
└── tasks.md
```

There's no `data-model.md`, since nothing is saved. There's no `contracts/`, since no command, message, or setting changes. There's no `quickstart.md`, since the issue's four commands already show the change.

### Source Code (repository root)

```text
wfctl/
└── _review_gate.py                          # the condition in _runs_in, and the new helper
tests/
├── test_accept_check_threat_model.py        # the record's lists, sent through the hook
└── test_review_gate.py                      # the edges of the rule, and the linear-time test
docs/architecture/
├── guard-skips-fixed-file-paths.md          # proposed, the user accepts it before any code
├── drawings/guard-skips-fixed-file-paths-data-flow.svg
└── guard-reads-fixed-file-names.md          # wfctl marks it superseded at that accept
changes/
└── 1499.fix.md                              # the release note
```

**Structure Decision**: the code stays in `wfctl/_review_gate.py`, where the condition is today. #1488 may change the same file in its own worktree, so the edit stays small.

## Design

### The helper

`_runs_fixed_file(word)` sits right after `_names_wfctl` and returns whether the word can only run a file with a fixed name that isn't wfctl. It matches the whole word against one compiled pattern:

1. `$K` or `${K}`, where the name holds only ASCII letters, digits, and `_`.
2. One or more parts, each a slash followed by one or more ASCII letters, digits, or `_ . @ % + , : -`. As a result, `$K//a.txt` and `$K/a.txt/` don't match, and stay refused.
3. The last part is captured. The answer is no if that part holds only dots, or contains `wfctl` in any letter case.

The parts can't hold a slash, so the pattern has one way to match any word and reads a long path in linear time.

### The condition

In `_runs_in`, the condition becomes:

```python
if 0 < i < len(words) - 1 and _names_wfctl(words[i - 1]) and (
    substituted
    or nested
    or piped
    or (i > 1 and _REDIRECT.match(words[i - 2]))
    or not _runs_fixed_file(words[i - 1])
):
```

The function already receives `substituted`, `nested`, and `piped`, and `_REDIRECT` is an existing pattern, so nothing new reads the shell. Each one keeps today's answer for a case in `spec.md § FR-003`:

1. `substituted` is true when the whole text holds a substitution, so a separator inside one can't clear it.
2. `nested` isn't empty when the guard is reading text from inside another command. The guard reads the inside of a substitution on its own, where the `$(` is gone, so `substituted` alone misses `$($K/x $A accept)`.
3. `piped` is true when a shell is among the text's commands. As today, `tmux` counts only when it chains its own commands.
4. `_REDIRECT` matches the word before a redirect's target, such as `>` in `> $K/log`.

The guard splits a command at `>&` and `>|`, so the fourth case doesn't see those two redirects. The record lists them as E21, among the forms the user is asked to give up.

The loop keeps no new state, and `opened` and `ticks` don't change.

### Order of work

1. Wait for the user to accept `guard-skips-fixed-file-paths.md`. No test or code is committed before then.
2. Commit the failing tests: the forms under "Must let through", the issue's four commands, the characters the rule allows, and the list of 20,000 variable paths. In the same commit, add the tests that pass today and must keep passing: the forms under "Must keep catching" and the edges of the rule.
3. Commit the code and `changes/1499.fix.md`, with every test passing.
4. Measure the 68 harmless commands and the seven saved sets with the real code, and run the record's forms with a stand-in.

## Validation

| What | How |
| --- | --- |
| The record's forms get the record's answers (FR-001 - FR-004) | Tests that read the record's lists and send each form through the hook |
| The saved must-refuse sets don't change (FR-005) | A run before and after the change, listing by id any command whose answer changed. A command that newly passes is a failure |
| The guard's other checks don't change (FR-006) | The full test suite, with no expectation loosened |
| No other shell reading is added (FR-007) | The code review group and the maintainer read the diff |
| The guard stays linear (FR-008) | `test_many_names_with_no_accept_are_read_in_linear_time`, and a new test with 20,000 variable paths |
| The PR reports the figures (FR-009, FR-010) | Read the PR body |

`research.md § R5` lists where the baseline, the seven saved sets, and the scoring script are. The baseline comes from #1128's branch, and one of its commands names that branch's worktree. The scoring script runs in this worktree and passes #1128's worktree to the hook as the command's working folder, as the original run did. From any other folder, the worktree check refuses that one command too, so the count is one higher. #1128's PR has merged, so take the measurement before that worktree is cleaned up. If it's already gone, report the count from this worktree and say that it includes that command.

No test or measurement runs a real person-only command. The forms run only with a stand-in that logs its arguments.

## Risks

1. **A newly allowed form nobody thought of.** The guard now reads `$K/x` as it already reads a path with its folder written out, so a newly allowed command should have a version today's guard already allows. That held for all 13,458 newly allowed commands we generated, in bash only. A form that breaks it isn't covered by the record, so the work stops and the user decides.
2. **#1488 changes the same file.** The edit is a few lines, so a conflict would be small.
3. **The figure of 21 comes from the branch the rule was chosen on.** The PR says so.
4. **The gap to #1128's target grows.** 47 refusals stay, 13 over the target of 34, where the earlier rule left 8. The user chose this on 2026-12-31.

## Complexity Tracking

No violations.

## Open for the maintainer

1. **PR-001**: whether #1499 goes on with a rule that keeps refusing every path inside a substitution, which clears fewer harmless commands.
   Answered: the maintainer, "Stricter. Write the replacement record, fix the plan, and run the second plan review. The user still accepts the record before any code." (given in the Wfctl-orch-google session and passed on to this one, 2026-12-31)
2. **PR-009**: whether the guard gives up a redirect to a path under a variable.
   Answered: the maintainer, with the same words. The stricter rule keeps refusing it, apart from `>&` and `>|`, which the replacement record lists for the user to accept.
