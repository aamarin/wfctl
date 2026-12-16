# Implementation Plan: Finding records and install history

**Branch**: `1159-finding-records` | **Date**: 2026-12-14 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this spec folder

## Summary

This branch delivers two issues, and each one's tests pass with the other's code removed.

1. #1159: after a review run completes, the agent records its disposition table with a new command, `wfctl review findings`. wfctl numbers each counted report's findings by its severity lines, refuses a table that leaves one out or a report whose findings it can't number, checks every correcting commit against git, and writes `findings.json` in the run folder. `wfctl measure` reads those files and reports raised, distinct, repeated, and per-disposition counts per run, group, and slot, and a security block that discloses nothing about any vulnerability.
2. #1125: every `wfctl install-skills` appends one `install` event per layer to the branch's event log after saving the manifest, and `wfctl measure` lists each install with its hash and dates each review run's bundle from it.

The technical approach is in `research.md`. The finding code goes in a new module, `wfctl/evidence/_findings.py`, which also takes the severity parser from `_measure/_sources.py`, so numbering and counting use one rule.

## Technical Context

**Language/Version**: Python 3.11+ (CI runs 3.11 and 3.13)
**Primary Dependencies**: `typer` and `rich`, already runtime dependencies. Nothing is added.
**Storage**: files in the branch's state directory: `findings.json` per run folder, and `install` lines in `events.jsonl`. Measurement adds two record kinds to `measurement-records.jsonl` in the spec folder.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, then `wfctl verify`. C17 is a walkthrough on an installed tree.
**Target Platform**: Linux and macOS, wherever wfctl runs today.
**Project Type**: CLI, with skills shipped as package data.
**Performance Goals**: `wfctl review findings` reads one run folder and runs at most one `git rev-list` plus one `git rev-parse` per commit, so it finishes in under a second on a branch of a few hundred commits. `wfctl measure` reads one more small file per run.
**Constraints**: no change to what completes a review run. No severity word, report format, or parser is added (FR-012c). Historical severity counts stay the same. No security finding's summary, evidence ref, rule, or commit SHA is written anywhere. No new import baseline line, so no `approve-imports` is needed. Minimal-complexity bias.
**Scale/Scope**: the 7,323 reports on the maintainer's machine are the largest set the format check has met. A run holds at most 20 reports.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`, so the gates come from `AGENTS.md` and the accepted records. Complexity Tracking records the substitution.

- [x] Validation plan exists: the three commands and `wfctl verify`, the cases in `test-plan.md` (C1 to C60), `uv run wfctl install-skills` with C17, which exercises the `code-review`, `reviewing-security`, and `fanning-out-code-review` edits from the installed tree (Order of work, step 5), and `uv run wfctl check config` and `uv run wfctl doctor` staying clean.
- [x] Complexity is justified: one new module and one new command. The module exists so the parser has one home (research R1). No abstraction, dependency, or infrastructure is added.
- [x] Ownership is stated:
  1. The agent decides each disposition, `same_as` link, evidence kind, and `vulnerability` value. wfctl can't, since each needs reading the code.
  2. wfctl decides which findings exist, their IDs, and whether every one has an entry. The agent shouldn't, since a table missing a row is the failure #1159 exists to catch.
  3. wfctl decides whether a commit is on the branch, by asking git, since the table is the agent's claim.
  4. wfctl decides which fields a security record withholds, in one function, until #1175 sets a project policy. An entry is a security finding by its group, its `security` flag, or a `vulnerability` of `confirmed` or `weakness` (research R5). wfctl withholds nothing when the trunk's `wfctl.json` sets `file_security_findings: true`, read by the filing reader, so the branch can't turn it on (research R8).
  5. Verification of a fix, distinct counts, and a run's bundle are derived at read time in `_summary.py` and stored nowhere (`session-state-is-re-derived`).
  6. `install-skills` records the bundle's hash, since only it knows the hash at install time.
- [x] `change-carries-release-note`: the branch adds `changes/1159.addition.md` and `changes/1125.addition.md`.
- [x] `testing-policy`: each "Fails before" case is committed failing before its code. The skill edits are installed and exercised (C17).
- [x] `contexts-are-packages`: `_findings.py` sits in the `evidence` package, imports `wfctl._review` (same context, as `_sources.py` already does), and is reached from `cli.py` through `wfctl.evidence`.
- [x] `security-change-needs-threat-model`: the withholding rule is a security control, so `finding-records-beside-reports` carries a threat model, including W9 and W10 for the opt-in setting, and the maintainer accepted it on 2026-12-14. `THREAT_MODEL.md` is committed, so `security-record-needs-baseline` adds no pass (research R15).
- [x] `a-rule-is-expressed-as-a-check`: the format rule and the "a security finding can't be deferred" rule are visible in the table and the reports, so both become refusals (research R2, R5).
- [x] `vendor-upstream-skills`: `code-review`, `reviewing-security`, and `fanning-out-code-review` aren't upstream-derived. The two upstream security reviews bundled under `reviewing-security` aren't edited.
- [x] `review-covers-unreviewed-commits` and `agent-signs-off-at-round-cap`: unchanged. A run completes without a table, and the agent sign-off reads reports as before.

Re-checked after Phase 1: the data model and contracts add no state the list above doesn't name. The rules the plan adds beyond the spec are listed under Complexity Tracking, and each has a case in the test plan.

## Design records read

Design records: 1 listed in design.md
  docs/architecture/design/1159-finding-identity-from-report-position.md

The two level-2 records, `finding-records-beside-reports` and `install-history-in-event-log`, accepted on 2026-12-14, were read beside it, and so were the accepted records for evidence-and-derivation, install-and-drift, and design-method that `wfctl arch context` prints. The level-3 record's Decision is amended on this branch to name `wfctl/evidence/_findings.py` instead of "the review context" (research R1).

## Project Structure

### Documentation (this feature)

```text
<spec folder>/
├── spec.md
├── design.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── review-findings.md
│   └── measure-findings.md
├── test-plan.md
└── tasks.md             # /speckit.tasks
```

### Source code (repository root)

```text
wfctl/
├── evidence/
│   ├── __init__.py              # re-exports record_findings, FindingsRefused
│   ├── _findings.py             # new: parser, format check, numbering, validation, withheld rule, writer
│   └── _measure/
│       ├── _sources.py          # imports the parser; finding_records(); install event fields
│       ├── _records.py          # wholesale replacement of a run's finding records in merge; _UNTIMED unchanged
│       ├── _collect.py          # calls finding_records
│       └── _summary.py          # dispositions per run, findings block, verification, installs
├── _review.py                   # run_at(); last_run_blocker and its own patterns stay as they are
├── cli.py                       # `review findings` command; install event after _save_manifest
└── agents/skills/
    ├── fanning-out-code-review/SKILL.md   # Step 4 format check, Step 5 recording step
    ├── code-review/SKILL.md               # every actionable finding in the severity form
    └── reviewing-security/SKILL.md        # same rule for the security report

docs/architecture/design/1159-finding-identity-from-report-position.md   # Decision names the module

changes/1159.addition.md
changes/1125.addition.md

tests/
├── test_findings.py             # #1159: the command, numbering, format check, validation (C1, C2, C4, C5, C7 - C9, C18 - C20, C23 - C25, C27 - C29, C32 - C34, C37 - C42, C50, C51, C55, C56, C58 - C60)
├── test_findings_measure.py     # #1159: measure (C3, C6, C10, C16, C21, C26, C31, C36, C43 - C46, C57)
└── test_install_history.py      # #1125: events and measure (C11 - C15, C22, C30, C35, C47, C48, C52 - C54)
```

The test files are split by issue, so deleting one issue's code fails only that issue's file (SC-005). `test_findings*.py` matches `_findings.py` in the light pass, so a change to the module runs both #1159 files.

### Order of work

0. Done: `finding-records-beside-reports` carries a `## Threat model` section for the withholding rule (research R15), and the maintainer accepted it on 2026-12-14.
1. The parser move, with C16 green before and after. This changes no behavior.
2. `_findings.py`, in this order:
   1. Numbering and the format check (C23 to C25, C55).
   2. Table validation: shape and coverage (C2, C7, C38, C39), dispositions and evidence (C19, C27, C28, C58), commits (C4, C5, C51), `same_as` (C8), and the security rule with `is_security_finding` and `withheld_fields` (C9, C34, C41, C42), and the opt-in setting (C59, C60).
   3. Run selection and re-judging (C18, C29, C32, C33), the format-correction comparison (C37, C56), and the writer (C1, C20, C40).
   4. The `review findings` command, and the check that completion and the agent sign-off are unchanged (C50).
3. Measurement of findings: records and merge (C21, C31, C36, C57), then the summary (C3, C6, C10, C26, C43 to C46).
4. The install event and its measurement (C11 to C15, C22, C30, C35, C47, C48, C52 to C54). This step is independent of 2 and 3.
5. The skill edits, then `uv run wfctl install-skills` and C17. The walkthrough exercises all three edited skills from the installed tree:
   1. One reviewer runs the installed `code-review` skill on a scratch run, and one runs `reviewing-security`. Each report writes its findings in the recognized severity form, so `wfctl review findings` numbers them with no format refusal.
   2. The coordinator follows the installed Step 4 on a report that raises one concern only in prose. It finds the concern while reconciling, and asks for a format correction instead of a new review.
   3. The coordinator follows Step 5 and records the table, including one record that a format refusal stops and a second that succeeds after the correction.
6. The release notes, then C49 in a scratch worktree before the PR. The record amendments are already committed (5a04683c and the threat model commit).

**Structure Decision**: the single wfctl package. The finding code joins `wfctl/evidence/`, and nothing moves between contexts.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records instead of a constitution | the repository has no `.specify/memory/constitution.md` | an empty gate list would pass any plan |
| Rules beyond the spec, listed below | each closes a gap the spec's requirements leave open, and each has a case | leaving them out lets a table the spec's intent rules out record without complaint |

The rules the plan adds beyond the spec, each with its source:

1. A security finding can't be `deferred` (research R5, from `resolving-engineering-findings`).
2. Evidence pairings: `deferred` needs `issue`, `none` needs `unverified`, `held` needs an unverified security finding, and an entry needs a `ref` unless its kind is `none` or wfctl withholds its `ref` (research R7). FR-002 says every entry carries a `ref`, and FR-008 forbids one on a security finding when the trunk doesn't opt in, so the plan reads FR-002's `ref` as required only where FR-008 allows it.
3. A field outside the table's list is refused (data-model rule 12).
4. A report that stopped counting after completion is refused (research R3).
5. A security finding is also one whose `vulnerability` is `confirmed` or `weakness`, one in a security group the branch adds, or a `same_as` duplicate of a security finding (research R5). FR-008 names only the group and the `security` flag, so this widens what's withheld and never narrows it.
6. wfctl compares a format correction with the kept original (research R14).
7. `rule` must be a rule name (research R2).
8. Only a full `verify` verifies a fix (research R11).

`/speckit.analyze` checks these against the spec. The spec was edited on the plan step only for the opt-in setting (FR-008e), so analyze may ask for FR lines to match the rest.
