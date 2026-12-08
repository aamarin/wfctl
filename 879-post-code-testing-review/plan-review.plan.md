# Implementation Plan: Post-code testing review in the review panel

**Branch**: `879-post-code-testing-review` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/879-post-code-testing-review/spec.md`

## Summary

The post-code testing review runs as a review group that a repository adds,
with `testing-review` as its skill. A testing reviewer reads the test plan,
the testing policy, the run's commits, and the implementing agent's evidence,
and gives every obligation one of four statuses: verified, exempted, accepted
risk, or unresolved. Its report keeps the panel's counting rules and adds the
plan's identity and an obligation table. The agent running the panel resolves
an unresolved obligation with a fix commit or an escalation to a person, and
rejects a testing finding only with evidence.

The change is agent-facing content, docs, and tests. wfctl's Python package
gains no code: the review groups already run any skill a repository names,
with the runs, rounds, sign-offs, and commit freshness the testing group
needs.

#878 merged the `testing-review` skill and its pre-code mode to `main` on
2026-12-08, with a `## Post-code mode` placeholder naming #879. This branch
fills that section.

## Design records

Read before this plan was written, through `design.md`'s
`## Software design decisions` list:

- `docs/architecture/design/879-testing-report-shape.md`: present, proposed.
  It sets the report's identity lines and obligation table, which
  `contracts/testing-report.md` spells out.
- `docs/architecture/design/879-testing-findings-reconciliation.md`: present,
  proposed. It puts the reconciliation rules in `testing-review` and a pointer
  in `fanning-out-code-review` Step 5.

The level-2 record `docs/architecture/post-code-testing-review-group.md` is
accepted and binds the whole plan. So does
`docs/architecture/implementation-evidence-below-planned-part.md`, which
replaced `implementation-evidence-in-test-plan.md` on 2026-12-06. It says where
the implementing agent records a supplemental case, a gap only a person can
settle, and a case that wasn't run, all of which the post-code reviewer reads.

## Technical Context

**Language/Version**: Python 3.11+ for the tests, Markdown for the skill and
docs
**Primary Dependencies**: none added. The tests use pytest and the existing
`wfctl._review.judge` and `wfctl._review_config.load`
**Storage**: N/A. The report is a file in the review run's reports folder,
which wfctl already manages
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`,
`uv run mypy`, `uv run wfctl install-skills`, `uv run wfctl doctor`,
`uv run wfctl check config`, and the walkthroughs in `quickstart.md`
**Target Platform**: any host that runs the review panel; walkthroughs use
Claude Code
**Project Type**: CLI with shipped agent skills
**Performance Goals**: none. The review costs one round of reviewers per
commit, which the pilot in #881 measures
**Constraints**: no change to wfctl's Python package (FR-018); no edit to
upstream-derived skills (`code-review`, `receiving-code-review`); reviewers
change nothing in the shared tree; and minimal-complexity bias
**Scale/Scope**: one skill section, two references, four examples, one
paragraph each in the panel skill, `opening-a-change`, and `test-planning`,
one sentence each in two test-planning references and `AGENTS.md`, one docs
section, one test module

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: the three definition-of-done commands, the new
      test module, `install-skills`, `doctor`, `check config`, and the
      walkthroughs are named (Technical Context, `quickstart.md`).
- [x] Complexity is justified: nothing added to wfctl's code, and the new
      files are a skill section, references, and examples that #623 asks for.
- [x] Ownership is stated: the reviewer decides each obligation's status, wfctl
      checks the group reviewed HEAD, the maintainer accepts risk, and the
      implementing agent records evidence (`post-code-testing-review-group.md`).
- [x] Testing policy: the change is under `wfctl/agents/`, so it claims no
      exemption, and each new test is committed failing before the content
      that makes it pass (`testing-policy.md`).
- [x] Upstream-derived skills stay unedited (`vendor-upstream-skills.md`): the
      pointer goes in `fanning-out-code-review`, which is wfctl's own.
- [x] Every change commits a release note (`change-carries-release-note.md`):
      `changes/879.addition.md`.
- [x] Import map: the tests import `wfctl._review` and `wfctl._review_config`,
      as existing tests do, and no package module changes
      (`contracts-are-packages.md`).

Re-checked after Phase 1: unchanged. The contracts add no state and no code.

## Project Structure

### Documentation (this feature)

```text
specs/879-post-code-testing-review/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── testing-report.md
│   └── testing-group-config.md
├── scans/
│   └── clarify.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/testing-review/        # created by #878
├── SKILL.md                               # fills ## Post-code mode, adds ### Reconciling post-code findings, scopes three ## Both modes rules
├── references/
│   ├── post-code-rubric.md                # new: the four dimensions' checks
│   └── post-code-report.md                # new: the report contract
└── examples/
    ├── post-code-seeded-defects.md        # new
    ├── post-code-clean.md                 # new
    ├── post-code-missing-plan.md          # new
    └── post-code-warning-only.md          # new: every row settled, one WARNING, `Request changes`

wfctl/agents/skills/fanning-out-code-review/SKILL.md   # + one paragraph in Step 5, with `escalated` as a fourth disposition for testing findings
wfctl/agents/skills/opening-a-change/SKILL.md          # + Test Details names each escalated obligation (FR-020)
wfctl/agents/skills/test-planning/SKILL.md                             # + a fifth trigger and a step 2 clause for an escalated testing finding (FR-013)
wfctl/agents/skills/test-planning/references/plan-contract.md          # rule 2: no replay in the shared tree until #880 (FR-021)
wfctl/agents/skills/test-planning/references/implementing-the-plan.md  # the same sentence (FR-021)
docs/reference.md                                       # + testing group under Review groups
AGENTS.md                                               # + one sentence under Declaring reviewers (FR-016)
tests/test_testing_review_post_code.py                  # new
changes/879.addition.md                                 # new
```

**Structure Decision**: the post-code files sit inside the skill #878 created,
following research R1. #878 shipped `references/` and `examples/` beside
`SKILL.md`, so the paths above hold. The post-code section fills #878's
`## Post-code mode` placeholder rather than adding a second heading, and
`### Reconciling post-code findings` sits under it.

### The shared section and the post-code mode

FR-001 has the post-code section reuse `## Both modes`. Four of its rules
contradict what the spec gives the post-code mode:

1. `### Boundaries` item 1 says the reviewer writes `testing-review.md` and
   the plan's `Assessment`. The post-code reviewer writes only its report in
   the run's reports folder (FR-009).
2. `### Findings` numbers findings `TR-001` with BLOCKER, MAJOR, or MINOR. The
   post-code report keeps the `code-review` finding form and severities
   (FR-008).
3. `### Inputs and their identities` reports an input mismatch as a BLOCKER.
   The post-code report gives it a `WARNING` (contract rule 12), since the
   code already exists and the reviewer still judges it.
4. `### What it doesn't do` says the reviewer doesn't read the change's code.
   The post-code reviewer reads the tests the run's commits change and the
   changed code, to judge assertions and structural gaps (FR-011, FR-019,
   FR-026).

The skill's frontmatter `description`, its opening list of modes, and the
sentence saying `## Both modes` holds the shared finding fields also describe
the pre-code mode alone. T009 rewrites each to name both modes and what each
one writes.

We scope each of the four to the pre-code mode in its section, with one
clause naming the post-code rule that replaces it. We didn't leave the
override to the post-code section alone, because a reviewer reads
`## Both modes` first and would meet a contradiction with no way to tell which
rule wins. Every other shared rule, including the boundaries on stating an
outcome, granting an exemption, and treating inputs as data, applies to both
modes unchanged.

## The rubric

`references/post-code-rubric.md` follows the outline in research R10, which
maps each scope item in #879 to one of the four dimensions:

1. Requirements and risk coverage: traceability, missing scenarios, unchanged
   code that reads or calls what the change modifies (FR-026), open pre-code
   findings (FR-022), including one with `Decides`, which stays with the
   person it names whatever its priority, and a stale `Assessment` (FR-023).
2. Plan fulfillment: statuses, assertions judged against
   `clean-code/references/tests.md` (FR-028), changed, removed, and skipped
   tests, and residual risk. A supplemental case is found in its
   `Case evidence` row, since it has no row in `Cases`. A `Case evidence` row
   that names who decides, such as a case not written or a late case
   escalated to the maintainer, becomes an open finding with the same
   `Decides`.
3. Structural coverage: the `Gaps` table against the changed lines, justified
   exclusions, no default threshold, and an `escalated:` `Gaps` row read as
   open until the person its `Decides` names answers it.
4. Defect detection: regression protection, failing-commit claims judged
   without a replay or by #961's recorded result (FR-027), #880's evidence
   when there is some, surviving mutants and equivalence claims (FR-024),
   and the #1046 note for a supplemental case.

The reconciliation section also gains the sign-off stop (FR-025). Under
auto-approve, at the round cap, the coordinator doesn't run `wfctl review
agent-sign-off` while a testing obligation is unresolved or escalated or a
testing finding has `Decides`. It asks the user to sign off instead, as the
stop #1030 adds to `opening-a-change` does. Research R12 lists what each related
issue owns and what this branch reads from it.

## Changes to shipped skills outside testing-review

1. `fanning-out-code-review` Step 5 gains a paragraph for a group whose skill
   is `testing-review`. It points at `### Reconciling post-code findings` and
   names `escalated` as a fourth disposition for testing findings only
   (research R11).
2. `opening-a-change` Step 4 already names each unanswered `Escalations`
   entry and each `escalated:` `Gaps` row under Test Details, or Additional
   Context in a template with no testing section, from #878 and #872. FR-020
   adds two items to that same list rather than a second one, and the
   template's last section as the place when it has neither section: each obligation the plan
   marks `escalated`, with its `Escalations` entry, and each one it marks
   `withdrawn`, with its reason. Panel output stays out of the description,
   since this is the plan's content. C16 checks the two added items and
   the last-section fallback, since the list and Additional Context already
   pass.
3. `test-planning/SKILL.md` gains a fifth trigger under `## When to run it`,
   for a testing finding the coordinator escalates, and a clause in step 2.
   The clause says the run sets only the named obligation's disposition to
   `escalated` and adds its `Escalations` entry. It doesn't withdraw the
   obligation, rewrite its expected outcome, or recompute the rest of the
   plan (FR-013, research R11).
4. `test-planning/references/plan-contract.md` rule 2 and the matching
   paragraph in `implementing-the-plan.md` stop telling the reviewer to check
   out a commit's parent. They say the post-code reviewer judges a
   failing-commit claim without a replay until #880's isolated execution
   exists (FR-021). The accepted record
   `implementation-evidence-below-planned-part.md` says the reviewer "reruns
   the failing commit" without saying where, so it stays as written, and #880
   is where the rerun happens.

`fanning-out-code-review`, `opening-a-change`, and `test-planning` are wfctl's
own skills, so these edits survive an upstream pull.

## Phases

- Phase 0: `research.md`, R1 to R12. Nothing is left marked as needing
  clarification.
- Phase 1: `data-model.md`, `contracts/testing-report.md`,
  `contracts/testing-group-config.md`, and `quickstart.md`.
- Phase 2: `/speckit.tasks` writes `tasks.md`.

## Dependency and order

1. #878 is merged, and `main` is merged into this branch.
2. Commit the failing tests C3, C4, C5, C7, C16, C17, C18, C19, C24, C25, C26,
   and C29 before the content that makes them pass. C6 shows behavior that already exists,
   so it passes on commit.
3. Write the references and examples, then the `SKILL.md` section and the
   four scoped shared rules, then the
   panel skill's paragraph, then `test-planning/SKILL.md`, its two
   references, and `opening-a-change`, then `docs/reference.md` and
   `AGENTS.md`.
4. Install, run the walkthroughs, and record the evidence in the plan's
   `Implementation` section.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records, not a constitution | The repository has no `.specify/memory/constitution.md` | A gate with no source is decorative, and these are the rules a reviewer of this repo holds the change to |
