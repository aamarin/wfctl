# Implementation Plan: stage attribution in wfctl measure

**Branch**: `1180-stage-attribution` | **Date**: 2026-12-14 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/1180-stage-attribution/spec.md`

## Summary

`wfctl measure` gives each delivery call a pipeline position and an activity with its basis, from an ordered list of evidence rules in a new module, `wfctl/evidence/_measure/_activity.py`. The collector keeps two facts it drops today: the verify run's `seconds`, and whether a commit carries a `Corrects` trailer. It also stops storing the status line in the `end` event's step. The summary keeps `breakdowns.stage` with a `basis` split, adds `breakdowns.position` and `attribution`, and moves `rules` to `classify 3`. Separately, only the call that runs a measurement counts as measuring overhead (FR-019).

## Design records read

Resolved from `design.md` by `reading-design-records`:

| Record | State | What it binds here |
| --- | --- | --- |
| docs/architecture/call-activity-from-evidence.md | accepted (agent, auto-approve) | Activity from records only, the three bases, and no branch-wide review start |
| docs/architecture/step-events-carry-task-counts.md | proposed, for the maintainer | Rule 8 and the task-count fields. Not built until the maintainer accepts it |
| docs/architecture/design/1180-activity-evidence-ladder.md | proposed | The module, `Context`, the rule functions, and the order |

Accepted records in force that constrain this plan: `measurement-evidence-kept-with-specs` (no commands or typed text in records), `contexts-are-packages` (imports stay inside `evidence`), `testing-policy` (failing test committed first), and `fix-commit-names-corrected-rule` (the trailer this reads). `1143-summary-derives-from-records` is proposed, and the plan keeps to it anyway, since the code already does.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none new. Standard library only in the changed modules.
**Storage**: the records file `measurement-records.jsonl` and the summary `measurement.json` in the spec folder. Both formats keep their version numbers (`measure-records 2`, schema 1), since every change is an added field.
**Testing**: pytest. `tests/test_measure_activity.py` (new), `tests/test_measure_summary.py`, `tests/test_measure_claude.py`, `tests/test_measure_records.py` or `tests/test_measure_collect.py` for the readers.
**Target Platform**: wherever `wfctl measure` runs. Git 2.32 or newer for `%(trailers:key=…,valueonly)`, which the corrections module already relies on.
**Project Type**: CLI
**Performance Goals**: classifying the 3,413 calls of the 1167 branch adds under one second to `wfctl measure`. The rules use sorted windows and a bisect per call, not a scan of all events per call.
**Constraints**: no model calls, no agent self-reports, deterministic output, and minimal complexity.
**Scale/Scope**: every branch measured after this ships, and a reclassification of the three comparison branches.

## Constitution Check

The repository has no `.specify/memory/constitution.md`. The gates come from `AGENTS.md`'s definition of done and the accepted records above.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the import check through `wfctl verify`, and the comparison over three branches (quickstart.md).
- [x] Complexity is justified: one new module, which `1180-activity-evidence-ladder` argues for against the baseline of growing `_stage`. No new dependency, event, or store in the base scope.
- [x] Ownership is stated: the activity and basis are wfctl's, computed from the records (`call-activity-from-evidence`). The task counts would be wfctl's, computed when the step is logged (`step-events-carry-task-counts`, proposed). Whether a commit corrects a finding is the fix commit's trailer, written by the agent under `resolving-engineering-findings`.
- [x] Failing test first: every new case marked `yes` under `Fails before` in test-plan.md is committed failing before its code.
- [x] Import boundaries: `_activity.py` imports only `_records` from inside `wfctl/evidence/_measure/`, so `check_imports.py` needs no baseline line.

Re-checked after Phase 1: unchanged.

## Project Structure

### Documentation (this feature)

```text
specs/1180-stage-attribution/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── measurement-summary.md
├── test-plan.md
└── tasks.md            # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/evidence/_measure/
├── _activity.py        # new: Label, Context, the rules, attribute, RULES
├── _summary.py         # _breakdowns calls attribute; _stage removed; position and attribution added
├── _sources.py         # verify seconds kept; step trimmed; digest input unchanged; commit_records gains corrects
├── _records.py         # step_name; events always take the new read; stored steps trimmed on merge
├── _claude.py          # measuring is per call, not per turn
└── _render.py          # basis columns, attribution lines, position table, compact line

tests/
├── test_measure_activity.py   # new: one test per rule, the order, windows, edge cases
├── test_measure_summary.py    # breakdown shape, reconciliation, digest, changed existing tests
├── test_measure_claude.py     # per-call measuring
└── test_measure_records.py    # event fields, step trimming, Corrects in a temporary repo

changes/1180.change.md          # release note
```

**Structure Decision**: one module added inside the existing `_measure` package, beside the summary it feeds. No new package, and nothing outside `wfctl/evidence/_measure/` changes, unless the maintainer accepts `step-events-carry-task-counts`, which adds two fields where `cli.py` logs `start` and `resume`.

## Record identity and migration

An event record's ID is `<ts>/<event>/<digest>`, where the digest hashes the fields the collector keeps (`_sources.event_records`). `merge` keys on the ID and never drops a stored record. If the digest covered the new fields or the trimmed step, every event collected before this change would get a second record with a new ID. Verify runs and sign-offs would count twice, and the old `end` record would keep its command text.

1. The digest keeps its current input. `event_records` computes it from the fields in the current `_EVENT_FIELDS` list, with `step` as the raw value, exactly as today. The new field `seconds` and the trimmed `step` are stored on the record and left out of the digest. A test builds an event log holding a `verify` event with `seconds` and an `end` event whose step is status text, collects it, and gets the IDs the current code gives the same log, with one record per event after a second collection.
2. A re-read event replaces the stored one. In `_records._better_evidence`, a record of kind `event` always takes the new read's values, since the event log is the only source and a later read is never a copy from another session. Events carry no session, so today's same-session test already passes for them, and the rule states that on purpose rather than by accident.
3. A stored step is trimmed even when the event log is gone. `merge` applies the same step trimming (`_records.step_name`, shared with `_sources`) to every stored `event` record, so the next collection removes the command text from an `end` record whose log was deleted. A test writes a records file holding an old `end` record, merges with no new events, and finds the step trimmed.
4. Commit and call records keep their IDs. A commit's ID is its sha, and a call's is its message ID, so `corrects` and the per-call `measurement` value overwrite the stored values on the next read, because `_better_evidence` already takes the new read for a record with the same session or no session.

## Where each rule's evidence comes from

- `_PLANNING_STEPS` moves from `_summary.py` to `_activity.py`, and `_summary.py` imports it from there. So `_activity.py` imports only `_records`, and nothing imports `_summary.py` from inside the rules.
- A run window is bounded by the review run records (`started`, `completed`), not by the `review-start` and `review-complete` events, since the runs are what the reports and slots link to. A run with no `started` time opens no window. A run never completed ends at the next run start in the same group, a sign-off event, or the next `start` or `resume` event, whichever comes first.
- The coordinator sessions in a window come from the calls' own `session`, so events need no session. Position is branch-wide, as FR-007 says: every call takes the step of the last `start` or `resume` before it, whichever session logged it.
- Two sessions are concurrent in a window only when each session's span starts before the other's ends. Spans that follow one another aren't concurrent, and neither are spans that touch, where one session's last call is at the same second as the other's first, since a restart can log its first call in the second the old session ended.
- A step that isn't one of the built-in steps maps to position `implementation`, as data-model.md says, and rule 10 gives it `implementation`, `inferred`. The records don't list the steps a repository declares (`extraction_record` keeps only the `wfctl.json` blob ID), so the rules can't tell a declared step from a mistyped one without reading the working tree, which the records-only rule forbids. A declared pass runs as part of building the change, so `implementation` is the label it would have taken anyway, and the contract's six position keys stay as they are.
- Rule 4 uses the existing `verify` call flag, which also matches `wfctl pre-open` and `wfctl arch check`. Both run checks, so both count as verification attempts. design.md's list of four commands is the short form.
- Rule 9 takes the label of the coordinator call in the same session that is latest at or before the subagent's first call, and gives every call of that subagent the same label. A subagent whose session has no coordinator call before it is `unattributed`, `no-step-event`.
- Rule 10, before any review run starts, gives `planning` for a planning position, `implementation` for `implement` and any step that isn't built in, and `unattributed`, `no-activity-evidence` for `review`, `pre-open`, and `complete`, as FR-006 says. After a review run has started, it gives `unattributed`, `no-evidence-after-review`.
- Rule 7 also reads the review pass records (FR-004b). `_activity._pass_windows` builds one window per finished pass made at a planning step, from the pass's `ts` to the next finished pass, a `review-start`, a sign-off, or a `start` or `resume` for another step. A plan pass's `severities` come from its scan section's `Open:` line, so a sum above zero makes the window correction. A testing pass has no `severities`, so its window gives `unattributed`, `pass-findings-not-recorded`. A pass at `implement` opens none, since the design passes run the testing review there and send no step event before code.

## Measuring time (FR-019, FR-020)

`_claude.py` stops spreading `measurement` across the turn, so only the call that runs a measurement carries it. `_summary._agent_time` then adds each call's share to `measuring_time` or `agent_time` by the call's own `measurement` value, instead of putting a whole turn into one of them. `measuring_turns` in `summarize` goes away. `_outcome` adds `seconds` to each verify entry from the event record, or null.

`summarize` adds `agent_effort`, the sum of the delivery calls' shares, coordinators and subagents both. A subagent's share runs from its previous call, and its first call takes none. A prompt in the subagent's session between two of its calls starts a new leg, so the leg's first call takes none either. `active_effort` stays unavailable, since it is a person's effort, which #1062 chose not to estimate.

## Implementation order

1. Readers first (`_sources.py`, `_claude.py`), since the rules need their fields. Each with its failing test committed first.
2. `_activity.py` with rules 1 - 7, 9, and 10, test by test.
3. `_summary.py` wiring and the changed existing tests.
4. `_render.py`.
5. The comparison over the three branches, written to `comparison.md` in the spec folder and summarized in the PR body.
6. Rule 8 and the event fields, only if the maintainer has accepted `step-events-carry-task-counts` by then.

The edits to `_sources.py` and `_summary.py` wait for #1159 to confirm the lines named in the contracts comment. Steps 2 and 4 don't touch either file and can go first. If #1159 hasn't answered by the time steps 2 and 4 are done, the edits go ahead as listed, since they're confined to the lines named in the comment, and the PR says which of #1159's planned changes would conflict, so whichever branch merges second rebases.

## Complexity Tracking

| Addition | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| `_activity.py` module | Ten rules, each with its own evidence, and a basis and reason per label | Growing `_stage` changes three places per rule in a file #1159 is editing (`1180-activity-evidence-ladder`) |
