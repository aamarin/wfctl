# Implementation Plan: Testing strategy discovery

**Branch**: `876-testing-strategy-discovery` | **Date**: 2026-11-28 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/876-testing-strategy-discovery/spec.md`

## Summary

wfctl ships a `testing-strategy` skill that reads a repository, interviews the
maintainer about what the repository doesn't say, and drafts the testing policy
as proposed architecture records. The maintainer accepts each one with `wfctl
arch accept`. The feature is four new files under `wfctl/agents/` (`SKILL.md`,
the template, the question bank, and the command wrapper), one line added to
`architecture-decisions`, one test file, the renamed decision record, wfctl's
own policy record and notes page produced by running the skill, and a release
note. No Python module under `wfctl/` changes, since the record
parser, `arch accept`, and `arch context` already handle everything the policy
records need (research R-003 and R-004). The one thing wfctl doesn't do is
mark an old repo-wide policy superseded when its revision is accepted, so the
skill does it on its next run (R-008).

Design records: 1 listed in design.md
  docs/architecture/design/876-skill-has-no-adapter.md

## Technical Context

**Language/Version**: Markdown for the skill. Python 3.11+ for the one new test.
**Primary Dependencies**: None new. The test uses `pytest` and reads files
from `wfctl/agents/`.
**Storage**: Markdown files under the arch root: policy records at the top
level, and the notes page under `domain/`.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run
mypy`. Then `uv run wfctl install-skills`, `uv run wfctl doctor`, and `wfctl
arch check-accept` on both proposed records. `uv run wfctl arch check <path>`
runs on each record once it's committed, since it takes one record and reports
only whether that record is committed and unmodified. The checks across the
record set are `doctor`'s. The skill
runs in `quickstart.md` cover what a test can't: a first run, a re-run on the
draft, area offers, the two adversarial prompts, an unattended run, a revision,
and pfms.
**Target Platform**: Any repository that installs wfctl's skills, through
Claude Code or another agent host that reads `.agents/skills/`.
**Project Type**: CLI with shipped agent skills. This feature adds only a skill.
**Performance Goals**: None. The cost budget for testing waits for #871.
**Constraints**: No change to any Python module under `wfctl/` (FR-004). No
adapter file (`876-skill-has-no-adapter`). No copied book or upstream text
(FR-005). Minimal-complexity bias.
**Scale/Scope**: One skill with two supporting files, one command wrapper, two
records, one notes page. Seven contexts on wfctl's domain page, so at most seven
area interviews on wfctl.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` and the accepted records, as Complexity Tracking records.

- [x] Validation plan exists: the three repository commands, `install-skills`
      plus `doctor`, `check-accept` on each proposed record, `arch check
      <path>` on each committed record, the new structural test, and the skill
      runs in `quickstart.md`.
- [x] Complexity is justified: the feature adds no abstraction, infrastructure,
      or dependency. The one new file outside the skill is a test, and R-006
      gives its reason.
- [x] Ownership is stated: the maintainer decides what each policy requires and
      relaxes, and accepts it. wfctl selects the policies that apply to a branch
      through `governs`. The skill drafts and never accepts. The notes page
      binds nothing. `records-hold-testing-policy` holds the argument.
- [x] `change-carries-release-note`: `changes/876.addition.md`, since an
      existing user gets something new and nothing they rely on changes.
- [x] `layer-model`: every new shipped file is under `wfctl/agents/`, and
      nothing under a dotted directory is edited by hand.
- [x] `vendor-upstream-skills`: no derived skill is edited. `testing-strategy`
      is wfctl's own, and `architecture-decisions`, which gains one line,
      carries no "Derived from" line either.
- [x] `a-rule-is-expressed-as-a-check`: the rules the shipped skill, the
      template, `architecture-decisions`, and wfctl's committed records and
      notes page can show get a test (R-006, checks 1 to 13). In a repository
      that installs the skill, the same record rules stay prose, since a check
      there needs a wfctl command and FR-004 rules that out. #890 adds that
      check to `wfctl doctor`'s record validation (§Follow-up issues). The
      rules about how the agent behaves in an interview don't show in any
      artifact, so they stay prose in `SKILL.md`, and the quickstart runs check
      them.
- [x] `knowledge-placement`: binding rules go in records under the arch root,
      and discovery notes go on a page under `domain/`.
- [x] `security-change-needs-threat-model`: not triggered. No check or gate is
      added, removed, loosened, or tightened.

Re-checked after Phase 1: all gates still pass. The data model adds no field
wfctl's code reads, and the contract adds no command.

## Project Structure

### Documentation (this feature)

```text
specs/876-testing-strategy-discovery/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── skill-output.md
├── plan-review.md       # the plan review's report
├── plan-review.plan.md  # the plan the last review read
├── checklists/
│   ├── requirements.md
│   └── analysis-report.md
├── scans/
│   ├── clarify.md
│   ├── plan-review.md
│   └── analyze.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/testing-strategy/
├── SKILL.md                     # the workflow, naming the wfctl commands it runs
├── policy-record-template.md    # repo-wide and area shapes and the notes-page lines (R-006)
└── references/
    └── question-bank.md         # discovery questions and the three area reasons

wfctl/agents/skills/architecture-decisions/
└── SKILL.md                     # one line reserving the testing-policy prefix and naming the rename exception (R-013)

wfctl/agents/commands/
└── testing-strategy.md          # one-line pointer, shaped like python-pattern-selection.md

tests/
└── test_testing_strategy_skill.py   # the thirteen structural checks in R-006

docs/architecture/
├── records-hold-testing-policy.md   # renamed from testing-policy-is-a-record.md (R-011)
├── testing-policy.md                # produced by running the skill on wfctl
├── drawings/                        # the renamed record's SVG; testing-policy's, if the run draws SVG
├── design/
│   └── 876-skill-has-no-adapter.md  # its reference to the renamed record changes
└── domain/
    └── testing-strategy.md          # notes page, produced by the same run

changes/
└── 876.addition.md
```

**Structure Decision**: The skill follows `architecture-decisions`' layout: the
template beside `SKILL.md`, and supporting text under `references/`. The skill
isn't mirrored into `.claude/skills/` (R-002).

The decision record's name starts with `testing-policy`, and its `governs` field
names two contexts, so a reader would take it for an area policy (R-011). It's
still proposed, so it's renamed to `records-hold-testing-policy`, with its
drawing, and edited in place to state five answers:

1. An area policy builds on whichever repo-wide policy is accepted.
2. A revision lists the area policies whose relaxations it changes.
3. The skill marks the old policy superseded on its first run after the
   maintainer accepts a revision (R-008).
4. Of two accepted policies with the same scope, the one whose `supersedes`
   names the other is in force. #877 to #879 build their readers from the
   record, so the rule has to be there and not only in this spec folder.
5. The `testing-policy` prefix is reserved for policy records (R-013).

`SKILL.md` covers every case `data-model.md` and `contracts/skill-output.md`
define, so none is left to the implementer. That includes an unattended run
(R-009, FR-017), a repository whose domain page names no contexts, a request
for an area policy before the repo-wide one is accepted (R-010), a revision of
an area policy, and a misnamed record (R-013).

### Order of work

1. Rename `testing-policy-is-a-record.md` and its drawing to
   `records-hold-testing-policy`, update the reference in
   `876-skill-has-no-adapter.md`, and add the five answers above. This comes
   first so the test's `testing-policy*.md` glob never finds the decision
   record.
2. Write the structural test. Checks 2, 3, 12, and 13 fail, and so do the
   template halves of checks 5 to 7, check 10, and the records half of checks
   5 to 11.
3. Write `policy-record-template.md` and `references/question-bank.md` from
   `data-model.md` and FR-016a. The template's outer fences are four
   backticks, longer than any fence inside them (R-006). The question bank
   holds the three reasons as the numbered items of an `## Area reasons`
   section, and tells the agent to name the evidence and the area it ties the
   evidence to, and to ask when that isn't plain.
4. Write `SKILL.md`, then the command wrapper, with the grants in R-012. Add
   the reserved-prefix line to `architecture-decisions`. Every check that
   failed in step 2 now passes, except the records half of checks 5 to 11.
5. Run `uv run wfctl install-skills`, then quickstart steps 1 to 3: the run on
   wfctl, and the re-run on the draft.
6. Commit `testing-policy.md`, its drawing, and `domain/testing-strategy.md`.
   The records half of checks 5 to 11 now passes, and the whole test is green.
7. **Pause for the maintainer.** They accept `records-hold-testing-policy` and
   `testing-policy` in their own terminal (quickstart step 4). Claude Code's
   auto mode can't run the accept command, and step 8 needs an accepted
   repo-wide policy.
8. Run quickstart steps 5 to 8: area offers and the sample area policy, the
   two adversarial prompts, the unattended run, the revision, and the
   misnamed record in a scratch copy, and pfms. Record what each found. Nothing from these steps is
   committed.
9. Write the release note, then run the definition of done.

The worktree guard blocks the PR while either record is proposed, so the
accepts in step 7 are also what lets the PR open.

### Follow-up issues

The plan leaves two changes to later issues, because each one changes Python
under `wfctl/`, which FR-004 rules out here. They're two issues rather than one,
since they change different commands and can ship in either order.

1. #890: `wfctl doctor`'s record validation
   (`_arch.validate`, where the orphan check behind R-006 check 8 already
   lives) reports a policy record that breaks the rules of R-006 checks 5 to 8
   in any repository, including a record that starts with `testing-policy` but
   isn't a policy (R-013). `wfctl arch accept` refuses to accept one. `wfctl
   arch check` isn't the place, since it checks one record's commit state and
   never reads the arch root. It starts after #877 merges, so the check
   enforces a format a reader has used.
2. #891: `wfctl arch accept` marks the record a revision
   names in `supersedes` as superseded, which replaces the skill's step in
   R-008.

`/speckit.decompose` doesn't file them, since it creates issues only from the
tasks in `tasks.md`, and neither follow-up has a task on this branch. Instead,
`tasks.md` carries one task that files both with `wfctl issue create`, with the
bodies written into the task. If the host refuses the create, the task runs
`wfctl report-block issue-create --reason "…"`, as decompose does, which holds
the step until the maintainer files them from their own shell. They're filed
as #890 and #891.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates taken from `AGENTS.md` and accepted records | The plan template asks for a gate source | Leaving the gates empty would make the check decorative |
| A Python test file in a feature that changes no Python under `wfctl/` | Thirteen spec rules are visible in the shipped files and wfctl's committed records, and need a check to stay true (R-006) | Prose alone leaves them unchecked after this branch merges |
| The skill edits an accepted record's `status` and `Log` | wfctl marks no predecessor superseded, and two accepted policies for one scope would give #877 to #879 contradictory rules (R-008). Check 8 catches the edit made too early | Changing `wfctl arch accept` breaks FR-004, and a hand edit by the maintainer is easy to miss |
| A proposed record is renamed, though `architecture-decisions` says a record is never renamed | Its name starts with the reserved prefix (R-011, R-013). The line this branch adds to `architecture-decisions` names a proposed misnamed record as the exception, so the next one needs no row here | Keeping the name means every reader has to know the exception |
