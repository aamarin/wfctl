# Implementation Plan: Review rounds record their findings

**Branch**: `1182-review-finding-records` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the two design records it lists

## Summary

`wfctl review findings` gains `--report plan-review|testing-review`. It reads the report in the spec folder, writes one entry per finding to `findings/<review>/<NNN>.json`, and fills in the decisions the agent gives. `wfctl measure` reads those files with its existing finding reader, and `wfctl status` gains a fifth readiness line for undecided MAJOR findings. The plan review and testing review instructions gain the recording step.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none added
**Storage**: JSON files in the spec folder, format `findings 1`
**Testing**: pytest, ruff, and mypy, through `uv run wfctl verify`; a walkthrough on an installed tree
**Target Platform**: the hosts wfctl runs on today
**Project Type**: CLI
**Performance Goals**: none. The readiness line reads two small files
**Constraints**: no gate changes, no second record format, and no change to the code review form of the command
**Scale/Scope**: reports hold up to about 60 findings, and a feature has up to about 10 rounds

## Constitution Check

The repository has no constitution. The gates below come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: `test-plan.md`, `uv run wfctl verify`, and the walkthrough in `quickstart.md`.
- [x] Complexity is justified: one new module, `_rounds.py`. `_findings.py` is 764 lines, and reading a report by its headings shares nothing with numbering severity lines.
- [x] Ownership is stated, below.
- [x] Imports follow the Context Map: the new module is in `wfctl/evidence/`, and `cli.py` and `_evidence.py` import it through the package.
- [x] The change commits a failing test before its code, and a release note.

### Ownership

| Value | Who computes it | Why not the other side |
| --- | --- | --- |
| Which findings a round holds | wfctl, from the report | The agent that skipped a finding can't report skipping it |
| Priority and status | the reviewer, in the report | wfctl doesn't judge a finding |
| Disposition and evidence | the agent, in its table | It takes reading the plan |
| Round number | wfctl, from the report's hash | A wrong number from the agent would overwrite a round |
| Whether a plan fix names the current plan | wfctl, by hashing the file | It's a fact on disk |

## Structure

### `wfctl/evidence/_rounds.py` (new)

1. `read_findings(review, text) -> list[Reported]` returns each finding's ID, severity, and status. It reads only headings under `## Findings` outside fenced blocks, and raises `FindingsRefused` with every problem and its line. Both the recorder and the status line call it, so they can't disagree about what the report holds.
2. `record_round(repo_root, agent_dir, spec_dir, review, table) -> RecordedRound` validates the table, builds the entries, and writes the file with `core.write_atomic`.
3. `missing_entries(reported, record) -> list[str]` names each finding with no entry. The recorder calls it before writing, and criterion 1's test calls it on a record with an entry removed.
4. `undecided_majors(spec_dir) -> list[str]` returns the IDs of the open MAJOR findings in `plan-review.md` with no disposition in the round whose hash matches the report. With no matching round, it returns every open MAJOR.

### `wfctl/evidence/_findings.py`

These helpers are used by both forms, so the rules stay in one place: `_shape_problems`, `_rule_problems`, `_security_findings`, `withheld_fields`, `_withhold_elsewhere`, `_branch_commits`, and `_resolve_commits`. Three need a parameter:

1. `_shape_problems` takes the fields that name a finding, `slot` and `n` for a run and `id` for a round.
2. `_rule_problems` takes whether a checked `doc` identity stands in for a commit. It's false for a run, so the code review rule is unchanged. While details are withheld, the identity is checked and then dropped, and the entry keeps only the kind `doc`. That gives a document fix what a commit has today, where wfctl checks the SHAs and stores their count. The stored record still holds no ref, so the accepted record's threat model holds as written. Any other ref on a withheld finding is refused, as today. Since no identity is stored, recording that round again after a later plan edit leaves the finding out of the table, and its decision is kept.
3. `_branch_commits` and `_resolve_commits` take the repository root instead of the whole run context.

### `wfctl/_plan_review.py`

`identity` hashes a file. It's split so the same hash can be taken of bytes, and `planned_part` returns the bytes of `test-plan.md` above the first `## Assessment`, `## Open clarifications`, or `## Implementation` line. `reviewed_identities` returns every row of `## Reviewed inputs`.

The plan review report lists `test-plan.md` by its whole-file hash, and the testing review lists it as `test-plan.md (planned part)`. For both reviews, the recorder compares a `test-plan.md` fix with the planned-part row in `testing-review.md`, since both reviews of one round read the same test plan. If there's no such row, it checks only that the identity is current.

### Measurement

1. `finding_records` in `_sources.py` also reads `findings/<review>/<NNN>.json` from the branch's spec folder. A round's record group is the report's file name, such as `plan-review.md`. A custom group can be named `testing-review`, but no group name can hold a dot, so the two never collide.
2. `_finding` accepts a round's ID and its `status`, through the same table of allowed values. It still copies no summary and no evidence ref.
   A round entry with a missing or unknown `status`, or an unknown `severity` or `disposition`, makes the whole round `invalid-entry`, since dropping the field would change the counts.
3. `_pass_entries` in `_summary.py` gives each pass the latest round recorded at or after it and before the next pass of its type. A pass with none keeps `unavailable`, with the reason `not-recorded`, which replaces today's `no-run-folder`. A round file that doesn't parse has no `recorded_at`, so it takes the file's modification time, and a readable round in the same window wins over it. The group totals leave out every finding of a round whose file can't be read, so counts stored by an earlier collection don't read as measured.
4. Round counts add `fixed` and `undecided`, and count only open findings as raised. Reports carry every fixed finding forward, so counting them as raised would grow each round. In the group totals, `raised`, `repeated`, `distinct`, and `by_disposition` add up the rounds, and `fixed` and `undecided` count each ID once, by its latest recorded round. A round counts as measured after its report is overwritten, since every round but the last one has been. Security counts per slot leave rounds out, since a round has no slot.
5. `measurement.md` gains a table of rounds with their raised, repeated, fixed, and undecided counts, shown only when a round was recorded.

### Status

`fact_plan_findings_decided(ev)` in `_evidence.py` is the fifth readiness line. It calls `undecided_majors`, reads no step state, and is `n/a` when there's no `plan-review.md`. A report or round file it can't read makes the line `unmet` with the reason. Nothing raises. The `facts` docstring says four, and so do `tests/test_status_facts.py` and `tests/test_report_verbs.py`, so all three change.

### Command

`review_findings_cmd` makes `group` optional and adds `--report`. It prints the count recorded, the count undecided, and the path.

### Instructions

1. `commands/plan-review.md`: a new section says to record a report at two points.
   1. After the scan file section is written, record both reports, with `[]` if nothing is decided yet.
   2. Before a reviewer overwrites a report, record what was decided about it. That covers a revise run, whether it edited the plan or declined every finding, and a `/test-planning` run that fixed `TR` findings, which comes right before the testing reviewer starts.

   The wrapper's `allowed-tools` gains `Bash(wfctl review findings*)`, and so does the grant list in `tests/test_plan_review_skill.py`.
2. `skills/plan-review/SKILL.md`: the summary step says that the invoking agent records the round. The method itself still writes only the report and the plan copy.
3. `skills/testing-review/SKILL.md`: the pre-code mode says the same for `testing-review.md`, on both routes.
4. `skills/design-passes/SKILL.md` runs the testing review on the no-spec route, so it gains both points, and the same grant in its `allowed-tools`.
5. `docs/reference.md`: the new option, the file, and the readiness line.

`#1195` is changing sections 1, 3, 6, and 8 of `commands/plan-review.md`. The recording step is its own section after section 7, with one sentence pointing to it from section 3, so the conflict stays small. Whichever merges second keeps both sides.

## Order of work

1. Report readers, with the refusals.
2. The recorder: rounds, links, plan identity, and withholding.
3. The command.
4. Measurement.
5. The readiness line.
6. Instructions, reference, and the release note.
7. Install, walkthrough, and the full verify.

Each step commits its failing tests first.

## Risks

1. A reviewer writes a report form the reader refuses. The refusal names the line, and the report can be corrected before it's recorded. Of 88 stored reports, 1 has a heading the reader refuses, and 4 have a MINOR count that disagrees with their findings.
2. The agent skips the recording step. Status then shows every open MAJOR as undecided, and measurement shows the round as unavailable, so the gap is visible.
3. The sharing in `_findings.py` changes code review recording. Its existing tests run unchanged.

## Project Structure

### Documentation (this feature)

```text
1182-review-finding-records/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/round-records.md
└── test-plan.md
```

### Source Code (repository root)

```text
wfctl/
├── _evidence.py                      # the readiness line
├── _plan_review.py                   # identities
├── cli.py                            # --report
├── evidence/
│   ├── __init__.py                   # exports
│   ├── _findings.py                  # shared rules
│   ├── _rounds.py                    # new
│   └── _measure/{_sources,_summary,_render,_collect}.py
└── agents/
    ├── commands/plan-review.md
    └── skills/{plan-review,testing-review,design-passes}/SKILL.md
tests/
├── test_rounds.py                    # new
├── test_rounds_measure.py            # new
├── test_rounds_status.py             # new
├── test_rounds_skill.py              # new
└── test_status_facts.py, test_report_verbs.py, test_findings_measure.py, test_plan_review_skill.py
docs/reference.md
changes/1182.addition.md
```

**Structure Decision**: the feature stays in the evidence context, beside the code it extends.
