# Implementation Plan: Test planning before implementation

**Branch**: `877-test-planning` | **Date**: 2026-12-01 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md` in this folder, `design.md`, and the two proposed records
`docs/architecture/test-plan-in-spec-folder.md` and
`docs/architecture/design/877-plan-records-input-identity.md`.

## Summary

Every change gets a written test plan before its code. wfctl ships a new skill,
`test-planning`, and a `/test-planning` command that writes `test-plan.md` in the
change's spec folder and refines it when its inputs change. The existing steps
reach the skill through sections added to their wrappers and layer skills. No
pipeline step or gate is added. The one addition to wfctl's Python is a
`content` tracker verb, which `wfctl issue content` runs to print an issue's
title and body so the plan can hash them (FR-009, FR-019).

The work is markdown under `wfctl/agents/`, the `content` verb, one new test
file, and a release note. The test file checks that the skill ships, that every wrapper that should
name it does, and that the references carry each failure family. The three
example plans come from walking the installed skill through real wfctl changes.

## Technical Context

**Language/Version**: Python 3.11+ for the tests. The deliverable is markdown
shipped as package data.
**Primary Dependencies**: None added. The tests use `importlib.resources` and
`pytest`, as `tests/test_testing_strategy_skill.py` does.
**Storage**: `test-plan.md` in the folder `wfctl feature-paths` names. It isn't
committed to this repository, and `wfctl store specs` saves it to `specs-trunk`
with the rest of the spec folder.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run
mypy`, `uv run wfctl install-skills`, and `uv run wfctl doctor`. The existing
cross-reference and frontmatter tests cover the new skill and command once they
ship.
**Target Platform**: Any agent host wfctl installs skills for. The skill
assumes the host can read files and run `wfctl`, `cat`, and
`git hash-object --stdin`, and nothing else.
**Project Type**: CLI with shipped agent skills.
**Performance Goals**: None. A plan is written once per step that refines it.
**Constraints**: No new pipeline step or gate, and no schema wfctl enforces
(FR-019). wfctl's Python changes only to add the `content` entry to the tracker
verb allowlist in `wfctl/tracker/_tracker.py` and its line in `wfctl issue`'s
help, since that verb reads the issue and enforces nothing. The Spec Kit-derived `SKILL.md` files stay
unedited (FR-020). The skill's guidance stays short, and the detail goes in its
references.
**Scale/Scope**: One new skill folder with six files, one new command wrapper,
sections in ten existing files, one test file, and one release note.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`, so the gates below
come from `AGENTS.md` and the accepted testing policy. Complexity Tracking
records the substitution.

- [x] Validation plan exists: the three commands in `AGENTS.md`'s Definition of
      done, `install-skills` and `doctor`, the new
      `tests/test_test_planning_skill.py`, and the three-case walkthrough in
      `quickstart.md`.
- [x] Complexity is justified: the change adds one skill, one wrapper, and one
      read-only tracker verb. The only structure beyond prose is the `Inputs` table, which
      `877-plan-records-input-identity.md` justifies against the no-identity
      baseline.
- [x] Ownership is stated: the planning agent writes the obligations, cases,
      and input identities. The issue, spec, and accepted records state the
      expected behavior, since otherwise the agent would invent the rule its
      own tests confirm. The assessor writes `Assessment`, since the planning
      agent would be grading its own plan. See `data-model.md`.
- [x] Every change commits a release note (`AGENTS.md`, Releasing):
      `changes/877.addition.md`.
- [x] A change under `wfctl/agents/` is exercised after `install-skills`, not
      only tested (`AGENTS.md`, Definition of done): `quickstart.md`.
- [x] Changes to Spec Kit-derived skills go in the wrappers (`AGENTS.md`,
      `vendor-upstream-skills`): every edit below is to a wrapper or to a
      skill wfctl owns.
- [x] The testing policy's exemption isn't claimed: the change is under
      `wfctl/agents/`, and `testing-policy.md` rules the exemption out there.

After Phase 1, all gates still pass. The contract adds no field wfctl reads.

## Project Structure

### Documentation (this feature)

```text
/workspaces/wfctl-specs/877-test-planning/
├── design.md            # brainstorm
├── spec.md              # specify, clarify
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1: the three-case walkthrough
├── contracts/
│   └── test-plan-contract.md   # Phase 1: sections and fields of test-plan.md
├── test-plan.md         # this feature's own plan
├── scans/               # clarify, plan review, analyze
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/test-planning/          # new
├── SKILL.md
├── references/
│   ├── plan-contract.md                    # from contracts/test-plan-contract.md
│   └── techniques-and-families.md          # techniques, P1 to P11 with test shapes
└── examples/
    ├── non-behavioral-edit.md              # #735, README and docs/reference.md
    ├── localized-bug.md                    # #699, shell-quote the pointer key
    └── cross-boundary-feature.md           # #877, this feature

wfctl/agents/commands/test-planning.md      # new wrapper

wfctl/agents/skills/speckit-brainstorm/SKILL.md   # seed the plan after design.md
wfctl/agents/commands/speckit.specify.md          # refine
wfctl/agents/commands/speckit.clarify.md          # refine
wfctl/agents/commands/speckit.plan.md             # refine
wfctl/agents/commands/speckit.tasks.md            # obligation IDs on test tasks
wfctl/agents/commands/speckit.analyze.md          # two HIGH findings
wfctl/agents/commands/speckit.decompose.md        # assign obligations
wfctl/agents/commands/speckit.implement.md        # compare identities, hand off
wfctl/agents/commands/plan-review.md              # review test-plan.md, write Assessment
wfctl/agents/skills/design-passes/SKILL.md        # step 4 runs test-planning

wfctl/tracker/_tracker.py                   # `content` in the verb allowlist
wfctl/agents/trackers/github.json           # GitHub's `content` command
wfctl/agents/skills/scaffold-tracker/SKILL.md     # documents `content`
wfctl/cli.py                                # `wfctl issue` help lists `content`

tests/test_test_planning_skill.py           # new
tests/test_tracker.py                       # pins GitHub's `content` command
changes/877.addition.md                     # new
```

**Structure Decision**: The skill follows `testing-strategy`'s layout, a
`SKILL.md` with a `references/` folder, and adds `examples/` for the three
plans. `test_every_file_a_skill_reads_from_its_own_folder_ships` checks that
each file `SKILL.md` names is in the bundle.

## Where plan review's part goes

FR-015 has plan review write the test plan's `Assessment`. That change goes in
the `/plan-review` command, `wfctl/agents/commands/plan-review.md`, and
`wfctl/agents/skills/plan-review/SKILL.md` stays unedited. This overrides
research R5 and R7, and item 4 of R8, which name the skill.

We put it in the command because the skill can't take it without breaking two
rules it already follows:

1. The skill's Boundaries say the review is read-only toward what it reviews,
   writes only the report and the plan copy, and gives no verdict on the work.
   Writing `Assessment` breaks all three.
2. `plan-review-boundaries` keeps the skill free of anything specific to
   wfctl, and `test_the_method_names_no_runner` checks that. `test-plan.md`
   and its sections belong to wfctl, so naming them in the skill fails that
   test.

The command already gives the method its pipeline inputs (section 4) and
writes the scan file from the method's report (section 7). The change follows
the same split:

1. Section 4 adds `FEATURE_DIR/test-plan.md` to the inputs the method reviews,
   with the role `test plan`. The method's verification lens reads it against
   the spec and reports each gap as a finding, and the report records its
   identity in `## Reviewed inputs`. If the file is missing, the command
   stops before the review and runs `/test-planning`, as FR-017 asks of every
   step that needs the plan.
2. A new step after the review replaces the `Assessment` section of
   `test-plan.md` from the report. The command writes it, not the method. The
   verdict is `gaps` when an open finding cites `test-plan.md`, with one bullet
   per such finding giving its ID and summary, and `adequate` otherwise. The
   command derives it from the findings, the same way it derives the scan
   file's verdict, so no judgment moves out of the method.
3. The revise and scan modes don't write `Assessment`, since neither runs a
   review.

The planning agent still never writes `Assessment`. Section 6 of the command
already runs the review apart from the session that wrote the plan where the
host allows a subagent, and the new step runs with it.

R8's wiring test checks that the command names `test-planning` and that the
skill still doesn't.

## Complexity Tracking

| Substitution | Why | Simpler alternative rejected because |
| --- | --- | --- |
| Gates from `AGENTS.md` and `testing-policy.md` in place of a constitution | The repository has no constitution file | A gate with no source checks nothing, and one taken from another project is false |
