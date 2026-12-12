# Implementation Plan: Delivery measurement as a tested wfctl command

**Branch**: `1143-measurement-capability` | **Date**: 2026-12-12 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md`, with `design.md` and `measurement-contract.md`

## Summary

`1062-measure.py` becomes a tested command, `wfctl measure`. Each source is read into records, the records are kept and only grow, and the summary and report are computed from them. wfctl also collects automatically for labelled issues, and each review run saves why it was started, how many findings earlier fixes caused, and the method versions.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none new. Standard library, `typer`, `git`, and the tracker backend
**Storage**: files in the branch's spec folder
**Testing**: `pytest` over fixture logs and a fixture repository, `ruff`, `mypy`
**Target Platform**: wherever wfctl runs
**Project Type**: CLI
**Performance Goals**: none set (research R8)
**Constraints**: no model call, commit, or push from a collection. No message text, command line, path, or credential in any file
**Scale/Scope**: one branch at a time

## Constitution Check

The repository has no constitution, so these gates come from its accepted records and testing policy.

- [x] Validation plan exists: `test-plan.md` and `quickstart.md`.
- [x] Complexity is justified: one new tracker verb (R5) and one new package (R1). The design record justifies the records file.
- [x] Ownership is stated: wfctl derives every value from a source. The agent states only the run reason and the from-fixes count, both marked `stated`.
- [x] Each agent has an entry in the reader table (`agent-facts-stay-per-context`).
- [x] A failing test comes before its code (`testing-policy`).

Re-checked after design: all hold.

## Project Structure

```text
wfctl/evidence/_measure/
├── __init__.py      # collect, collect_if_enrolled
├── _records.py      # record kinds, merge, read, write
├── _claude.py       # Claude Code reader
├── _sources.py      # events, review runs, scans, git, install manifest
├── _enrollment.py   # label history and recovery intervals
├── _summary.py      # summary from records
└── _render.py       # measurement.md and the compact lines
wfctl/evidence/__init__.py          # lazy exports
wfctl/_review.py                    # reason, from_fixes, method on a run
wfctl/cli.py                        # measure; review start options; collection at check, end, pre-open
wfctl/tracker/_tracker.py           # label-events
wfctl/tracker/backends/github/      # its config line and script
wfctl/agents/commands/plan-review.md               # Reason and From fixes lines
wfctl/agents/skills/fanning-out-code-review/       # pass --reason and --from-fixes
docs/reference.md, changes/1143.addition.md
tests/test_measure*.py, tests/fixtures/measure/
```

**Structure Decision**: single project. The reader, the sources, and the summary are separate modules so a second agent adds only a reader.

## Which calls belong to the branch

`_claude.py` counts a call only when its log line's `gitBranch` is the measured branch, so sessions of other branches in the same folder are left out (research R9). A line with no `gitBranch` inside an interval isn't counted, and the values it could have added to read `partial`.

The reader looks in the log folders of the branch's worktree (from `git worktree list`) and of the main checkout. When the branch has no worktree, it also looks at the folder a sibling of the main checkout or of another worktree would have had, and marks what it finds there `inferred`. When no folder holds a line of this branch, usage values are `unavailable`.

## Plan and testing review passes

Neither review has a run folder, so each pass is its own `review-pass` record (research R10).

1. A plan review pass is one `## Review <timestamp>` section of the plan review scan. A section takes only the last write of `plan-review.md` that comes after the previous section and at or before its own timestamp. A reviewer's calls are linked to a pass by the subagent's write of the report, the method R3 uses for run reports.
2. A testing review pass is one write of `testing-review.md`, by a reviewer subagent or by a session that ran the review in place. It needs no scan section, since the no-spec route writes none and a testing review can run outside `/plan-review`. The pass is recorded when the same writer then wrote `test-plan.md`, since replacing its `Assessment` section is the review's last step.
3. Every other reviewer is an interrupted pass, listed as unrecorded with attribution `inferred`. That covers three cases: a writer of `plan-review.md` whose write no section takes, a writer of `testing-review.md` with no later write of `test-plan.md`, and a subagent that read the `plan-review` or `testing-review` skill file and wrote neither report nor a review run's report.
4. A pass with a linked subagent is identified by its type and that subagent. Without one, a plan pass is identified by its type and section timestamp, and a testing pass by its type and the time of its report write. So when a collection lists a pass as unrecorded and it's finished later, the newer record replaces it instead of adding a second one. Each call of a linked subagent stores that identity. A session's own calls aren't split by pass, so a pass run in place has `unavailable` tokens.
5. The method is read from what was true at the pass's time: the wfctl version and bundle hash from the latest `install` or `extraction` record before it, and the trunk's `wfctl.json` blob from the trunk's last commit before it. Each is `inferred`, and `unavailable` when no such record or commit exists.

## Delivery order

Each step is usable on its own.

1. Records, the Claude Code reader, and the summary, matching the script's totals.
2. The command and the report.
3. Review reason, from-fixes, and method, then the review iterations list.
4. Label history and automatic collection.

`1062-measure.py` stays where it is, since the pilot's baselines cite it.

## Risks

- The reader depends on Claude Code's log format, which can change without notice. Fixtures pin what it reads today, and a value it can't read is `unavailable`.
- Fixtures for #1114 and #1115 are rebuilt from record shapes, since their logs are gone.
- Collection at `wfctl end` also runs from the automatic restart, so a slow read delays a restart.

## Complexity Tracking

None.
