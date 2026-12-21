# Implementation Plan: A branch's measurement counts only the reviews it can prove are its own

**Branch**: `1038-delivery-measurements` | **Date**: 2026-12-21 | **Spec**: spec.md
**Input**: Feature specification from the branch's spec folder, `spec.md`

## Summary

A branch's measurement counts a review, round, finding, or token figure only when its own records prove it, and reports the rest as unknown with the possible range. wfctl writes a `review-round` event to the branch's own event log whenever it saves a plan or testing round, and that event is the only evidence that confirms a round in a shared folder. One step in the summary decides every ownership mark. The review entries, the finding counts, the new ownership block, the report, and the round-limit cost estimate all read those marks, so they can't disagree.

The change keeps every record it reads, including unknown and left-out reviews, so the future baseline report can still use them. It keeps review findings, development rework, and escaped production defects apart, and it adds no evaluation of them. `research.md` lists the evidence gaps that would stop the baseline report from answering its questions.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none added; `typer` and `rich` as today
**Storage**: the branch's `events.jsonl` in its state folder; `measurement-records.jsonl`, `measurement.json`, and `measurement.md` in the spec folder
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `wfctl verify --light` after each fix, one full `wfctl verify` before the PR
**Target Platform**: wherever wfctl runs, Linux and macOS
**Project Type**: single project, CLI
**Performance Goals**: no measurable change; the ownership step is one pass over records already in memory
**Constraints**: minimal-complexity bias; no new dependency on #1341 or #1342; no private project detail in any published file
**Scale/Scope**: one epic folder holds tens of passes and rounds

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records `wfctl arch context` printed.

- [x] Validation plan exists: the three commands, the light and full verify, and the cases in `test-plan.md`.
- [x] Complexity is justified: one new event, two new fields on existing records, two new fields on each review entry, one summary block, and one `rounds` list beside `reviews`. No new module, class, or dependency. The `rounds` list keeps each round's evidence in the summary once rounds stop being attached to passes by time (FR-005, FR-021).
- [x] Ownership is stated: the round recorder writes the round event, since it alone knows whether a save created the round (research R1). `_summary.py` derives every mark from the records, since the records are what the spec store keeps and a rebuild needs no state folder (R4, R5). The maintainer decides any correction to a historical mark.
- [x] `measurement-evidence-kept-with-specs`: wfctl never judges quality, keeps records apart from the summary, and never reads unknown as confirmed or as 0.
- [x] `contexts-are-packages`: every change is inside `wfctl/evidence/`, plus `cli.py`, which is wiring. `_rounds.py` already imports `core`, which is shared, so no new import crosses a context.
- [x] `finding-records-beside-reports`: `_findings.py`'s record fields are unchanged, since a sibling branch owns them. This branch adds nothing to a finding record.
- [x] `session-state-is-re-derived`: the marks are recomputed on every `wfctl measure` from the records, never carried from an older summary.

Post-design re-check: still passes. Phase 1 and the plan reviews added no structure beyond the list above.

## Project Structure

### Documentation (this feature)

```text
<spec folder>/
├── plan.md
├── research.md          # decisions R1 - R8 and evidence gaps G1 - G7
├── data-model.md
├── quickstart.md
├── contracts/cli-and-report.md
├── test-plan.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── cli.py                          # review findings --report: pass the state folder, print the warning
└── evidence/
    ├── _rounds.py                  # record_round writes the review-round event; RecordedRound.ownership_logged
    ├── _cap_facts.py               # round_cost reads kind, ownership, and token availability
    └── _measure/
        ├── _sources.py             # event_records keeps review-round fields; _round_records keeps recorded_at
        ├── _summary.py             # _ownership step, kind and ownership on entries, rounds list, ownership block, schema 2
        └── _render.py              # unknown-ownership lines, table markers, rounds table from the rounds list, compact line

tests/
├── test_measure_collect.py         # shared-folder collections
├── test_measure_summary.py         # ownership marks, ranges, tokens, the block
├── test_measure_reviews.py         # review entries and the report lines
├── test_rounds_measure.py          # the round event and its write failure
└── test_review_cap_facts.py        # the cost estimate
```

**Structure Decision**: the existing single-project layout, with every test file already present. `/speckit.tasks` places each case in one of them. `docs/reference.md` "Measuring a delivery" is updated beside the code.

## Evidence for the future baseline report

The maintainer asked on 2026-12-21 that this change preserve enough evidence for a later evaluation of review effectiveness, efficiency, reliability, and accuracy, without doing it. The plan meets that in three ways:

1. The records file keeps every review, round, finding, and round event, whatever its ownership (FR-021). Only the summary's confirmed totals leave anything out.
2. Each review entry keeps its existing evidence: findings per slot, dispositions, evidence kind, requested and observed models, method, tokens, and seconds. Each run record keeps the head and base it reviewed.
3. The three outcomes stay apart. Findings and their dispositions are review evidence, fix commits and from-fixes counts are rework evidence, and nothing in the measurement counts or names an escaped production defect.

`research.md` G1 - G7 lists what the records still can't answer. The gaps that matter most are that no record independently validates or classifies a finding (G1, G2, G5), that a plan or testing pass has no elapsed time (G4), and that no release or deployment milestone is recorded (G6). None is closed on this branch.

## Where the review rules are stated

The first three plan reviews settled several counting rules (PR-015 to PR-018, PR-027, PR-029, PR-030). Earlier versions of this plan stated them here and let them override `data-model.md` and `research.md`. That left two files saying different things, and fixes kept landing in one and not the other (PR-031). Each rule now has one statement:

1. `data-model.md` states which figures count only confirmed records, what a plan or testing pass takes from its neighbours, the `rounds` list, the ownership block's counts, and the cost estimate's rule.
2. `research.md` R5 and R6 give the reasoning for where ownership is decided and how the cost estimate reads it.
3. `contracts/cli-and-report.md` gives the report's wording, including the "Review rounds" table.

A branch with its own folder pairs passes, sections, and rounds by time as before, and every figure it reports stays the same.

## Reassessment

### Delivery

- Round: 003

Fixes caused two material defects across three plan reviews (PR-029 from the PR-016 fix, and PR-032 from the PR-024 fix), so the whole delivery was reassessed before the next fix. The design holds up, and no record or boundary changes. The churn came from this plan stating rules that overrode `data-model.md` and `research.md`, which a revise run isn't allowed to edit (PR-031), and from a test plan pinned at a fine grain to those overriding rules. We chose one cleanup pass: fold the rules into `data-model.md`, fix the open test plan findings against it, and have the maintainer sign off the plan review instead of running a fourth round. We didn't choose a fourth round because the same split would still be there for it to find.

### PR-032

- Round: 003

1. Intended outcome: the ownership block counts every review entry by its mark, and the counts reach the cost estimate only through confirmed runs (FR-006, FR-012).
2. Failure mechanism: each correction (PR-005, then PR-024) added a case to C18 from the plan's override section, and PR-024's case added an incomplete `code` run that no source says has an entry. `docs/reference.md` says an incomplete run writes no review state.
3. Earlier corrections assumed the counting rule was already stated in one place. It was split between the plan and `data-model.md`, which still named only rounds.
4. Choice: continue. `data-model.md` now states what has an entry (review entry item 6) and what the block counts, so C18 derives from one statement. We didn't redesign, since the counting rule itself is right.
5. Affected: O20, C18.

### PR-033

- Round: 003

1. Intended outcome: every existing figure counts confirmed records only, in both directions, while a classified security finding stays apart from an owned one (FR-014).
2. Failure mechanism: each correction (PR-006 for rework, PR-025 for security) showed one figure leaving unknown records out, and never showed the confirmed records still counting.
3. Earlier corrections assumed a one-directional case was enough. A summary that empties a figure in every shared folder passes all of them.
4. Choice: continue. C25 now asserts each figure in both directions: groups, effort, security, and dispositions. That closes the class for every figure `data-model.md` lists, not only security.
5. Affected: O29, C25.

## Risks

1. A sibling branch owns `_scope.py` and `_findings.py`'s record fields. This plan edits neither, and a field rename there would need a rebase here.
2. A round's `finding-table` record gains `recorded_at`. `_records.merge` replaces a stored `finding-table` record with the one read now, so the field arrives on the next `wfctl measure`. A round whose file is gone keeps its stored record without the field, so it reads `unknown`, which is the safe direction.

## Complexity Tracking

None. Every gate passes.
