# Implementation Plan: Accepting a revision marks the old record superseded

**Branch**: `891-accept-marks-superseded` | **Date**: 2026-12-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/workspaces/wfctl-specs/891-accept-marks-superseded/spec.md`

## Summary

When the maintainer accepts a record whose `supersedes` field names an
accepted record, `wfctl arch accept` marks that older record superseded in the
same run. It changes the older record's status and appends one `Log` line,
using the `supersede` function that already exists.

The work has three parts:

1. A new function in `wfctl/arch/_records.py`, `predecessor_outcome`, checks
   the revision's `supersedes` field against the loaded records. It returns
   what the accept does with the older record: mark it, leave it, or refuse.
2. `arch_accept_cmd` in `wfctl/cli.py` calls it before any write. A refusal
   prints under the existing `✗ <slug> cannot be accepted yet.` header. A dry
   run prints what it would do. A real run accepts the revision first, then
   calls `supersede` on the older record.
3. The `testing-strategy` skill loses section 7 and the lines that point to it.
   The `architecture-decisions` skill loses the checklist line asking the
   author to mark the older record.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer` and `rich`, already in use. Nothing new.
**Storage**: Markdown records under the arch root (`wfctl arch-root`), edited in
place by `_set_status`, which writes atomically.
**Testing**: `uv run pytest -q` with new tests against a temp arch root, `uv run
ruff check wfctl/ tests/`, `uv run mypy`, then `uv run wfctl install-skills`
and `uv run wfctl doctor`.
**Target Platform**: The `wfctl` CLI on Linux and macOS.
**Project Type**: CLI.
**Performance Goals**: None. The accept already loads every record.
**Constraints**: Keep the accept path narrow, since open PR #907 edits the same
command. Don't change who may run the accept or how it asks (FR-011), and add
no parameter to `accept`. Minimal-complexity bias.
**Scale/Scope**: One record and the one record it names.

## Design records

Design records: none. `design.md` records no level-3 decision, and `wfctl step
none brainstorm.software-design` records why. This plan follows two level-2
records: `docs/architecture/accept-supersedes-predecessor.md` (proposed) and
the amended `docs/architecture/records-hold-testing-policy.md`.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`, so the gates below come from
`AGENTS.md`. Complexity Tracking records the substitution.

- [x] Validation plan exists: the three commands in Technical Context, a test
      for each acceptance scenario in stories 1 - 4 and the failed-write edge
      case, and `install-skills` followed by reading the two edited skill
      sections.
- [x] Complexity is justified: one function and one dataclass in the module
      that already writes record status changes. No new dependency or layer.
- [x] Ownership is stated: see Ownership below.
- [x] Definition of done (`AGENTS.md`): the three commands pass, and the branch
      commits a release note at `changes/891.change.md`.
- [x] Import map (`check_imports.py`): `cli.py` already imports `wfctl.arch`,
      and the new names are exported from that package. No new arrow, baseline
      line, or package.
- [x] Skill changes verified by use (`AGENTS.md`): the edited skills under
      `wfctl/agents/skills/` are installed with `uv run wfctl install-skills`
      and read back.
- [x] Narrow accept path: no change to `_refuse_unprotected`, the terminal
      check, the `ask` rules, or the signature of `accept`.

Re-checked after Phase 1: unchanged.

## Ownership

1. The records module decides what happens to the older record. It reads the
   record format already, including `status`, `supersedes`, and the `Log`
   section, so `predecessor_outcome` goes beside `supersede` and
   `superseded_by`. The CLI would have to parse the format a second time to
   decide this itself.
2. The CLI prints the outcome and runs the two writes in order. It holds the
   date, the console, and the exit code. `accept_blockers` and `kind_refusals`
   split the work the same way.
3. The maintainer decides that the revision replaces the older record, by
   accepting the revision. wfctl records that decision and never makes it.

## Approach

### `predecessor_outcome(record, records) -> Predecessor | None`

The function returns `None` when `record.supersedes` is empty. Otherwise it
returns a `Predecessor` holding the older slug, the older `Record` when one
exists, a `kind` of `mark`, `leave`, or `refuse`, and a `message`.

It checks the cases in this order:

| Case | Kind | Message |
| --- | --- | --- |
| `supersedes` names the revision | refuse | `supersedes itself` |
| No record has that slug | refuse | `supersedes 'x', which is not a record here` |
| Its status is empty | refuse | `supersedes 'x', which has no status wfctl can read` |
| It's `accepted` and has no `## Log` section | refuse | `supersedes 'x', which has no ## Log section to record it in` |
| It's `accepted` | mark | `x would be marked superseded.` |
| It's `superseded`, and `superseded_by` names the revision | leave | `x is already superseded by new.` |
| It's `superseded`, and `superseded_by` names another record | leave | `x is already superseded by other, so it stays as it is.` |
| It's `superseded`, and no `Log` line names a successor | leave | `x is already superseded, so it stays as it is.` |
| It's `proposed`, `rejected`, or `retired` | leave | `x is <status>, so it stays as it is.` |

The first two messages use `validate`'s wording, so `wfctl arch check` and the
accept describe the same problem the same way. The `## Log` check uses
`_log_bounds`, the same reader `_set_status` uses, so the check and the write
agree on where the section is.

### `arch_accept_cmd`

1. Compute `pred = None if redraw else _arch.predecessor_outcome(record,
   records)`. A redraw sign-off changes no other record (FR-008).
2. When `pred.kind` is `refuse`, append `pred.message` to `blockers`, after the
   lines `accept_blockers` returned. This settles the order clarify deferred.
   Under the `✗` header, the revision's blockers print first and the supersedes
   line second. The `kind_refusals` lines still print after the header block,
   as they do today.
3. In a dry run, after the `✓ … dry run, nothing written.` line, print
   `  x would be marked superseded.` for a mark, or `ℹ <message>` for a leave.
4. In a real run, accept the revision as today. Then, for a mark, call
   `_arch.supersede(pred.record, date, f"by {record.slug}")`.
   - On success, print `✓ x is superseded by new` and `  Logged: <entry>`.
   - On `ValueError` or `OSError`, print `✗ x could not be marked superseded:
     <reason>`, then `  Add this line to its ## Log and set its status to
     superseded:` and `  - <date>  superseded  — by new`, and exit 1. A
     formatter split out of `_append_log` builds that line, so it matches what
     the write would have produced.
   - For a leave, print `ℹ <message>` after the usual two lines.
5. A record with no `supersedes` gets `pred = None`, and every step above is
   skipped, so its output is unchanged (FR-010).

An amended accepted record that is being accepted again takes the same path as
a proposed record (US1 scenario 3).

The promotable listing printed when the slug is missing or misspelled uses
`acceptable`, which takes one record and doesn't see the record set. A revision
naming a missing record still appears there and then refuses when accepted. We
left it that way because widening `acceptable` changes a function PR #907 also
reads, and the refusal names the fix.

### Skills

- `wfctl/agents/skills/testing-strategy/SKILL.md`: delete section 7, "Mark a
  superseded policy", and the lines that send the reader to it. Sections 8 - 12
  keep their numbers. Where the skill describes revising a policy, say that
  accepting the revision marks the old policy superseded. Leave the other rules
  alone, since #893 edits them.
- `wfctl/agents/skills/architecture-decisions/SKILL.md`: delete the
  Verification checklist item asking the author to mark the older record.
- `wfctl/agents/skills/code-review/SKILL.md` line 53, and two docstrings in
  `tests/test_testing_strategy_skill.py`: stop saying `/testing-strategy`
  marks the old policy.

## Project Structure

### Documentation (this feature)

```text
/workspaces/wfctl-specs/891-accept-marks-superseded/
├── design.md
├── spec.md
├── plan.md              # this file
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── accept-output.md
├── scans/
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── arch/
│   ├── __init__.py          # export predecessor_outcome, Predecessor, and format_log_line
│   └── _records.py          # Predecessor, predecessor_outcome, format_log_line shared with _append_log
├── cli.py                   # arch_accept_cmd calls predecessor_outcome and supersede
└── agents/skills/
    ├── testing-strategy/SKILL.md
    ├── architecture-decisions/SKILL.md
    └── code-review/SKILL.md

tests/
├── test_arch_records.py         # predecessor_outcome, one test per case
├── test_arch_accept.py          # real accept: mark, leave, refuse, failed write, no supersedes, reaccept, redraw
├── test_arch_accept_dry_run.py  # dry run and check-accept
└── test_testing_strategy_skill.py  # docstrings only

changes/891.change.md
```

**Structure Decision**: The change stays inside the `wfctl/arch` package and
`cli.py`. No new module.

## Complexity Tracking

| Item | Why | Simpler alternative rejected because |
| --- | --- | --- |
| Gates taken from `AGENTS.md` | The repo has no constitution file. | A gate with no source checks nothing. |
| `Predecessor` dataclass | The CLI needs the slug, the record, the kind, and the message together. | A tuple of four positional values is easy to unpack in the wrong order. |
