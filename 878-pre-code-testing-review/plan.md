# Implementation Plan: Pre-code testing review

**Branch**: `878-pre-code-testing-review` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

wfctl ships a new `testing-review` skill whose pre-code mode reads a change's
`test-plan.md` with a fresh context and reports its gaps to `testing-review.md`.
Two existing hosts run it: `/plan-review` on the spec route, before the plan
review method, and step 4 of the design passes on the no-spec route, after
`/test-planning`. The plan review carries each open testing finding into
`plan-review.md`, so its BLOCKER count stays the one gate on the spec route.
The plan's `Assessment` names the identity of its planned part, the text above
`## Assessment`, so a later refinement is detected. The change is agent
instructions and tests only. wfctl's Python code doesn't change
(`pre-code-testing-review.md`, Consequences).

## Technical Context

**Language/Version**: Markdown skill and command files under `wfctl/agents/`;
tests in Python 3.11+
**Primary Dependencies**: none new; `pytest` for tests
**Storage**: files in the spec folder (`testing-review.md`, `test-plan.md`'s
`Assessment`); nothing in wfctl's state dir
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`,
`uv run mypy`, and walkthroughs of the installed skill after
`uv run wfctl install-skills`
**Target Platform**: Claude Code and any agent host that runs the installed
skills
**Project Type**: CLI with a packaged skills tree
**Performance Goals**: a light-plan review fits in one subagent run; no
numeric target
**Constraints**: no new pipeline step, no new gate, no Python change beyond
comments and help text (FR-021); spec-kit-derived `SKILL.md` files stay
unedited (`vendor-upstream-skills`); the plan review method's `SKILL.md` stays
free of the test plan (test `test_the_plan_review_method_stays_free_of_the_test_plan`)
**Scale/Scope**: one new skill with two references and two examples; edits to
five existing agent files and two example plans; one new test module

## Design records

Read per `reading-design-records` from `design.md` § Software design decisions:

- `docs/architecture/design/878-assessment-names-planned-part.md`: present,
  `proposed`. The planned part is the text before the first of three headings,
  hashed through `cat` and a three-expression `sed`. This plan follows it in
  the contract, both hosts, and implement.

The level-2 record `docs/architecture/pre-code-testing-review.md` is accepted
and binds the host split, the authority limits, and the no-spec stop.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`. The gates below come from
`AGENTS.md` and the accepted records, as the template's comment asks.

- [x] Validation plan exists: the three definition-of-done commands, a new
      `tests/test_testing_review_skill.py`, edits to
      `tests/test_test_planning_skill.py`, and the walkthroughs the test plan
      lists (C14 - C18, C24, C28).
- [x] Complexity is justified: one skill, reused by two hosts that already
      exist. No new command, no new pass, and no Python.
- [x] Ownership is stated: the testing reviewer computes the findings and the
      planned part's identity at review time; any reading step recomputes the
      identity; the planning agent can't write `Assessment`, since it would be
      grading its own plan (`pre-code-testing-review.md`, Owns truth).
- [x] `AGENTS.md`: a change under `wfctl/agents/` runs `install-skills` and is
      exercised. Planned as walkthroughs.
- [x] `testing-policy.md`: the behavior change commits a failing test before the
      code. Every `new:` case marked `Fails before` is committed failing first.
- [x] `vendor-upstream-skills`: no spec-kit-derived `SKILL.md` is edited. The
      implement change goes in `commands/speckit.implement.md`.
- [x] `knowledge-placement.md`: guidance for the reviewer goes in its skill, the
      constraint is in the records, and no `AGENTS.md` edit is needed.

## Project Structure

### Documentation (this feature)

```text
878-pre-code-testing-review/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── testing-review-report.md
│   └── assessment-section.md
├── test-plan.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/testing-review/
├── SKILL.md                         # new: shared section, pre-code mode, post-code heading
├── references/
│   ├── pre-code-rubric.md           # new: the dimensions and what each challenges
│   └── report-format.md             # new: testing-review.md and the Assessment lines
└── examples/
    ├── light-plan-report.md         # new: a review of the localized-bug example, seeded with a gap
    └── exemption-claim-report.md    # new: a review of the non-behavioral example's claim

wfctl/agents/commands/plan-review.md           # testing reviewer first, carried findings, Assessment, input check, coverage row, grant
wfctl/agents/commands/speckit.implement.md     # stop on a stale Assessment, grant
wfctl/agents/skills/design-passes/SKILL.md     # step 4 runs the reviewer, one reassessment, the stop
wfctl/agents/skills/test-planning/SKILL.md     # rule 3 and the description name the no-spec assessor
wfctl/agents/skills/test-planning/references/plan-contract.md   # Assessment, planned part, step table
wfctl/agents/skills/test-planning/examples/localized-bug.md     # new pending line
wfctl/agents/skills/test-planning/examples/non-behavioral-edit.md  # new pending line

tests/test_testing_review_skill.py   # new
tests/test_test_planning_skill.py    # pending line and contract changes
changes/878.addition.md              # release note
```

**Structure Decision**: one skill directory with references and examples, the
same layout `test-planning` uses. The hosts change in place. No slash command is
added, since both hosts run the skill by path and a person never runs a
pre-code review on its own (research R4).

## Phase details

### Phase A: the skill (FR-001 - FR-009, FR-016, FR-018, FR-019)

`SKILL.md` carries:

1. Frontmatter: `name: testing-review`, and a description naming both modes and
   when each runs. No `allowed-tools`: both hosts read the skill by path inside
   their own session or a subagent, so the grants that apply are the host's
   (PR-004). The grant sites are in Phase B and Phase C.
2. `## Both modes`, with four subsections: `Boundaries`, `Inputs and their
   identities`, `Findings`, and `Dispositions and authority`. The boundaries
   say the reviewer writes two things, `testing-review.md` and the plan's
   `Assessment`, on both routes, and nothing else (PR-009).
3. `## Pre-code mode`: when it runs and who hosts it, the depth table, the
   steps, what it writes, and two edge cases: no testing policy applies (any
   exemption claim is one no policy grants), and no fresh context is available
   (the review runs in the session and the scope says so).
4. `## Post-code mode`: one paragraph saying #879 adds it and no rubric.
5. Every `TR` finding's evidence names `test-plan.md` and the plan element it is
   about, since every pre-code finding is about the test plan. That is what lets
   `/plan-review` route a carried finding to `/test-planning` (PR-003).

`references/pre-code-rubric.md` names the dimensions FR-004 lists, each with
what to challenge and the plan section it reads. `references/report-format.md`
gives `testing-review.md`'s sections in order and the `Assessment` lines.
The two examples are reports on the test-planning skill's two no-spec example
plans, marked illustrative.

### Phase B: the spec route host (FR-010 - FR-012, FR-021, FR-023)

`commands/plan-review.md` changes in seven places:

1. §1's input check gains one comparison and keeps one exclusion. The
   whole-file `test-plan.md` row in `plan-review.md` stays skipped (row 4), since
   the review still changes that file after recording it. The new comparison
   recomputes the planned part and compares it with the `test-plan.md (planned
   part)` row of `testing-review.md`. A mismatch chooses review. When
   `testing-review.md` is missing, as for a feature reviewed before this
   shipped, there is nothing to compare and the check chooses review, so the
   first run after the upgrade gets a testing review. A match leaves the other
   rows to decide, so revise is still chosen when every row matches (PR-008).
2. §1's mode table: a carried `TR` finding cites `test-plan.md` through its own
   evidence (Phase A item 5), so an open `TR` BLOCKER that doesn't also cite
   `plan.md` chooses review, as any BLOCKER citing only the test plan does
   today. §4.6 then runs `/test-planning` with it before the review (PR-003).
3. §4 gains an item: the testing review report, whose open findings the method
   reviewer carries into `plan-review.md` at the same priority, with the `TR`
   ID and the `test-plan.md` evidence in the finding.
4. §6 gains the order: start the testing reviewer first, with the skill's
   pre-code mode; once it writes `testing-review.md` and `Assessment`, start the
   plan review reviewer with the report as an input. Both run in one
   `/plan-review` run, which is one round under the review cap (FR-023).
5. §5.6 stops writing `Assessment`, since the testing reviewer now writes it
   (FR-008). The section says so, and says that a plan review finding citing
   `test-plan.md` stays in `plan-review.md` and reaches the plan through revise
   mode. It also says, beside the verdict rule, that a report's existence isn't a
   pass and that `adequate` doesn't mean the tests pass (FR-019, PR-007).
6. §7: the `Testing adequacy` coverage row, after `Adversarial implementation
   and verification`. Its status follows the `TR` findings carried into
   `plan-review.md`: `Outstanding` with any open, `Resolved` when all are fixed,
   `Clear` with none, and `Deferred (testing review did not run: <why>)` when
   the testing reviewer couldn't run, such as with `test-plan.md` missing after
   `/test-planning` (PR-011). A plan review finding about the test plan with no
   `TR` ID reports under `Adversarial implementation and verification`, as
   today. The verdict rule doesn't change.
7. Frontmatter: the exact `sed` grant from research R2, which is where the spec
   route runs the planned part command (PR-004).

### Phase C: the no-spec host and implement (FR-013 - FR-015, FR-022)

Design passes step 4 runs the reviewer after `/test-planning`, sends open
BLOCKERs back to `/test-planning` once, reassesses, and stops when a BLOCKER is
still open. The stop names each open finding and who decides it (FR-015). A
reassessment that marks every BLOCKER `fixed` goes on to the failing test.
Before the failing test, it recomputes the planned part and doesn't go on while
`Assessment` reads `gaps` with an open BLOCKER and a matching `Reviewed` line; a
mismatch reassesses. Step 4 also says that a report's existence isn't a pass and
that `adequate` doesn't mean the tests pass (FR-019, PR-007).

Design passes has no command wrapper and no `allowed-tools`, so the no-spec
route runs the planned part command under the session's own permission settings,
the same as every other command in that skill (PR-004).

`commands/speckit.implement.md` adds the planned part check to its existing
input recompute, in this order (PR-002):

1. The existing recompute of `Inputs` runs first, and a mismatch still stops
   implement and sends it to `/test-planning`, as today.
2. Then, with `Inputs` matching, implement reads `Assessment`:
   - `Pending: plan review hasn't assessed this plan yet.`: implement goes on
     only when the `plan-review` pass reads `skipped`, which a person's
     `wfctl step none plan.plan-review` gives, and says so. Otherwise it stops
     and names `/plan-review`.
   - A `Reviewed: plan.md …` line with no planned part, from a plan reviewed
     before this shipped: implement goes on and says the plan has no testing
     review, since the plan review pass already accepted it.
   - A `Reviewed: test-plan.md (planned part) …` line: implement recomputes the
     planned part. A mismatch stops implement and names `/plan-review`. A match
     goes on.
3. The same check runs again where implement recomputes `Inputs` before its
   completion record (step 9b today), so a refinement made during implement is
   caught before the step completes.

The exact `sed` grant joins the wrapper's `allowed-tools`.

### Phase D: the contract and examples (FR-017, FR-008, FR-009)

`plan-contract.md`'s `Assessment` subsection gets both routes' writers, the new
no-spec pending line, the `adequate`/`gaps` shape, and the planned part
definition with its command. The step table's `/plan-review`, implement, and
design passes rows name the planned part check. The two no-spec example plans
get the new pending line. `test-planning/SKILL.md` rule 3 names the no-spec
assessor.

### Order and test-first

Each phase commits its failing tests first (`testing-policy.md`): the new test
module for A, then the host and contract assertions for B - D, each seen failing
before the text that passes it. Walkthroughs run after `install-skills` on the
finished tree.

## Coordination

- #879 adds `## Post-code mode` to the same `SKILL.md` after this merges. A
  comment on #879 names the shared section and what it fixes: the finding
  fields, the `TR` prefix for pre-code findings, the dispositions vocabulary,
  and the authority limits.
- #681 can add its three spec questions to the no-spec run. A comment on #681
  names the input the reviewer already records (`exceptions/spec.md`).
- #912 keeps the wfctl check that reads the `Reviewed` line. A comment on #912
  names the planned part definition.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| A second report file on the spec route (`testing-review.md` beside `plan-review.md`) | Both routes record the same assessment in one shape, and #879 reads it | Writing the findings straight into `plan-review.md` leaves the no-spec route with no shape to match (`pre-code-testing-review.md`, Considered) |
