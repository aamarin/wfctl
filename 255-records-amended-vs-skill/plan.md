# Implementation Plan: An amended record needs a new accept

**Branch**: `255-records-amended-vs-skill` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/home/pfms/wfctl-specs/255-records-amended-vs-skill/spec.md`

## Summary

The record gate, which the worktree guard and the pre-open step both run, gains
a check for accepted records whose text a branch changed. A new function in the
`arch` package compares a record's text at the merge base with its text at the
commit the PR opens from, and reports which of four cases applies: an edit with
no `amended` line, a rewritten `Log`, an edit to a record the branch also
supersedes or retires, or an `amended` line with no `accepted` line after it.
The first three become a new `fix` check in the record gate. The fourth joins
the existing list of records nobody has accepted. `needs_reaccept` uses the
same rule as the fourth case, so `wfctl arch accept` takes every record the
guard lists as awaiting (research R6).

The `architecture-decisions` skill allows an amendment that keeps the decision
and leaves the threat model alone (R7). `opening-a-change` says what to do
about each new refusal (R9). `testing-strategy` and `software-design-decisions`
keep their records on the supersede path with a reason that still holds (R8).
`threat-model.md` item 2 and its codes line keep a changed threat model, added
codes included, on the supersede path, with the security reviewers' bar as the
reason (R7).

## Design records

`design.md` lists no level-3 record; its `## Software design decisions` section
holds one line of prose saying each context made no structural choice. State:
`none`. The level-2 record this plan is written against is
`docs/architecture/amended-record-needs-new-accept.md` (proposed).

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer` and `rich`, as today; no new dependency
**Storage**: N/A. The check reads records through git, and the pre-open result
in the state dir gains one check name.
**Testing**: `uv run pytest -q`, with the new and changed tests the source tree
below lists and `test-plan.md` traces; `uv run ruff check wfctl/ tests/`;
`uv run mypy`; `uv run wfctl install-skills` and a walkthrough of the installed
skill
**Target Platform**: wherever wfctl runs (Linux and macOS, git 2.x)
**Project Type**: CLI
**Performance Goals**: the guard runs before every Bash call that matches
`gh pr create` or `gh pr merge`. A refusal now runs `touched` three times
(once more than today, 1 + 2n calls), `git merge-base` twice, and per changed
record one `git ls-tree` and up to two `git show` calls in each of two checks
(6n). For n = 3 records, that's about 27 extra git calls, each under the
guard's existing per-call timeout (research R5).
**Constraints**: the guard imports no `typer`, `rich`, or `_evidence` at module
level (`_record_gate.py`'s docstring); any git error refuses; imports follow the
Context Map (`_record_gate.py` is in `evidence-and-derivation` and imports the
`wfctl.arch` package, which it already does).
**Scale/Scope**: about 80 records under the arch root, of which a branch
usually changes 0 - 3.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md`, as recorded under Complexity Tracking.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/
      tests/`, `uv run mypy`, the release note check, the import check, the
      test plan's cases, and the walkthrough of the installed skill.
- [x] Complexity is justified: in `arch`, the pure function
      `amendment_problems` with its helpers `agreed_text` and
      `_amended_since_accept`, which `needs_reaccept` now calls; in
      `_record_gate`, the `_record_changes` helper and one check function
      beside the existing two. No new abstraction, infrastructure, or
      dependency.
- [x] Ownership is stated: wfctl computes whether a branch changed an accepted
      record's text and whether an `accepted` line follows the change, from git.
      The agent can't be trusted to report it, since it made the change. The
      user decides whether the amended text still says what they agreed to
      (`amended-record-needs-new-accept.md`, Owns truth).
- [x] (AGENTS.md) A change under `wfctl/agents/` runs `uv run wfctl
      install-skills` and exercises the changed skill.
- [x] (AGENTS.md) The branch commits `changes/255.change.md`. An existing user
      notices the guard refusing a PR it used to let through, so the category
      is `change`.
- [x] (AGENTS.md) Imports follow the Context Map. `_record_gate.py` imports the
      new function from the `wfctl.arch` package, not from `wfctl.arch._records`,
      and the package re-exports it lazily like `redraw_only`. No baseline line,
      map arrow, or shared package is added, so `approve-imports` isn't needed.
- [x] (testing-policy.md) Each behavior change commits its failing test before
      the code.

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/255-records-amended-vs-skill/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── guard-output.md
├── test-plan.md
├── checklists/requirements.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/
├── arch/
│   ├── __init__.py              # re-export amendment_problems lazily
│   └── _records.py              # new: amendment_problems, agreed_text,
│                                # _amended_since_accept; needs_reaccept
│                                # calls _amended_since_accept
├── _record_gate.py              # new: _record_changes helper and the
│                                # unlogged_edits check; unaccepted lists
│                                # awaiting amendments; refusal prints both
├── evidence/_pre_open.py        # CHECKS gains record-unlogged-edit
└── agents/skills/
    ├── architecture-decisions/SKILL.md        # amendment section (FR-012, FR-017)
    ├── architecture-decisions/references/threat-model.md  # item 2 and the codes line
    ├── opening-a-change/SKILL.md              # the refusal entries (FR-018)
    ├── software-design-decisions/SKILL.md     # new reason (FR-019)
    └── testing-strategy/SKILL.md              # new reason (FR-019)

tests/
├── test_amendment_records.py    # new: amendment_problems unit cases and the
│                                # run over every record under the arch root
├── test_record_gate.py          # new cases; two assertions on the old last line change
├── test_pre_open.py             # new case; the pinned four-name check list gains
│                                # record-unlogged-edit, and SHIPPED (the record
│                                # checks) gains it too
├── test_arch_accept.py          # new case: accept takes amended-then-implemented (L7)
├── test_threat_model_skills.py  # the "needs a superseding record" assertion keeps
│                                # the supersede path and checks the new reason
└── test_amendment_skill.py      # new skill-text test (C15)

AGENTS.md                        # the guard paragraph names amended records
changes/255.change.md
```

**Structure Decision**: the comparison is a pure function of two texts in the
`arch` package, beside `redraw_only`, because `arch` owns the record format
(frontmatter, `## Log`, `Log` line words) and already gives the guard one such
function. `_record_gate.py` owns the git reads and the problems, as it does for
the two existing checks.

## Phase 0 and Phase 1

- [research.md](research.md): nine decisions, each with the alternative it beat.
- [data-model.md](data-model.md): the agreed text, the `Log`, the four
  outcomes, and the one rule the gate and the accept share.
- [contracts/guard-output.md](contracts/guard-output.md): the guard's new
  refusal lines, the pre-open check name, and the changed last line.
- [quickstart.md](quickstart.md): how to see each case on a scratch branch.

Post-design Constitution Check: unchanged, all gates pass.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates taken from `AGENTS.md` instead of a constitution | The repository has no `.specify/memory/constitution.md` | A gate with no source is decorative, and `AGENTS.md` is the repository's definition of done |
