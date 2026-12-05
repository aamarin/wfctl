# Implementation Plan: Test implementation methodology

**Branch**: `872-test-implementation-methodology` | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md`

## Summary

The implementing agent gets one written method for turning a test plan's cases into tests, on both routes. The plan-bound workflow (test-first commits, failing for the right reason, reuse, gap analysis, evidence) goes into a new reference in the `test-planning` skill, and language-agnostic test craft goes into `clean-code/references/tests.md`. The plan contract gains an eleventh section, `Implementation`, whose pending line the planning agent writes on a new plan and which the implementing agent fills in. The implement wrapper and step 4 of the design passes point at the new reference. No Python under `wfctl/` changes.

## Technical Context

**Language/Version**: Markdown skill files; Python 3.11+ for the tests that read them
**Primary Dependencies**: none added
**Storage**: `test-plan.md` in the spec folder, saved by `wfctl store specs`
**Testing**: pytest tests in the shape of `tests/test_test_planning_skill.py`; `uv run wfctl install-skills` and a walkthrough of the installed reference on this branch's own implement
**Target Platform**: any agent host wfctl installs into
**Project Type**: CLI and shipped agent skills
**Performance Goals**: N/A
**Constraints**: no new pipeline step, wfctl check, or skill; no edit to a Spec Kit-derived `SKILL.md`; the policy record format stays as #890 checks it; minimal-complexity bias
**Scale/Scope**: two new or changed references, four wrapper or skill edits, two example plans, one `AGENTS.md` paragraph, one source map table, tests

## Constitution Check

The repository has no `.specify/memory/constitution.md`. The gates come from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the release note, `uv run wfctl doctor`, and a walkthrough after `uv run wfctl install-skills` (AGENTS.md, Definition of done).
- [x] Complexity is justified: one new reference file, justified in `872-test-guidance-split-by-reason-to-change`; no new dependency.
- [x] Ownership is stated: the implementing agent writes the `Implementation` section, and the testing reviewer and maintainer judge it (`implementation-evidence-in-test-plan`).
- [x] Spec Kit-derived files untouched: guidance for the spec route goes in `commands/speckit.implement.md`, not `speckit-implement/SKILL.md` (#364).
- [x] A failing test committed before the change that makes it pass (`testing-policy.md`).

## Design records

- `docs/architecture/implementation-evidence-in-test-plan.md`: accepted by the agent under auto-approve. Read before Phase 1.
- `docs/architecture/design/872-test-guidance-split-by-reason-to-change.md`: proposed. Read before Phase 1.

## Project Structure

### Documentation (this feature)

```text
<spec folder>/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/implementation-section.md
├── test-plan.md
└── tasks.md
```

### Source Code (repository root)

```text
wfctl/agents/skills/test-planning/
├── SKILL.md                                  # names the new reference; `Fails before` meaning; rule: a rerun keeps Implementation
├── references/plan-contract.md               # eleventh section, last; `Fails before` meaning; implement and design passes rows
├── references/implementing-the-plan.md       # NEW: the plan-bound workflow
└── examples/localized-bug.md, cross-boundary-feature.md   # gain an Implementation section marked illustrative, placeholder ids
wfctl/agents/skills/clean-code/references/
├── tests.md                                  # level, assertions, fixtures and data, doubles, isolation, determinism, run cadence, coverage
└── source-map.md                             # testing sources and what was checked
wfctl/agents/skills/design-passes/SKILL.md    # step 4 points at the reference; step 5 finishes the gap analysis and Implementation before step 6
wfctl/agents/commands/speckit.implement.md    # test section points at the reference; `Fails before` meaning; finish Implementation before step complete
wfctl/agents/commands/plan-review.md          # 5.6: a missing Assessment goes before Open clarifications, not at the end
AGENTS.md                                     # wfctl's changed-code coverage command
tests/test_test_planning_skill.py             # eleven sections; routing; rules
tests/test_clean_code_tests_reference.py      # NEW: craft topics, no plan vocabulary
changes/872.addition.md
```

**Structure Decision**: guidance only, inside the existing skills, as `872-test-guidance-split-by-reason-to-change` decides.

## Implementation order

Every test here reads a file, so a test for a file that doesn't exist yet would fail on `FileNotFoundError`, which isn't evidence (FR-004). The order avoids that:

1. Commit a stub `implementing-the-plan.md` holding only its title, so the tests that read it fail on their assertions. Every other file the tests read already exists.
2. Write the tests, run each, see an assertion failure, and commit them, recording each failing commit in this branch's `Implementation` section as it goes. This branch follows the evidence contract in `contracts/implementation-section.md` and the accepted record while the reference is still a stub, and C9 says so.
3. Fill `implementing-the-plan.md`, then the contract and skill edits, then the wrapper, design passes, and `/plan-review` edits, then `tests.md` and the source map. Commit after each group with its tests passing.
4. The two examples, marked illustrative, then `AGENTS.md`.
5. Install the skills and walk through the installed reference for the gap analysis and the rest of this branch's `Implementation` section, then check one recorded failing commit as quickstart step 4 says.
6. File the follow-up issue for a check that reads failing commits.

## Running tests

The change adds no run step. Focused tests run while each task is written, `wfctl verify --light` runs at the end of implement as the wrapper already says, and one full `wfctl verify` runs before the PR. The craft reference describes that cadence in general terms, and the wfctl commands stay in `AGENTS.md` and the wrapper.

## Sub-features

This feature isn't decomposed. For one that is, each sub-feature writes only its own cases' rows in the parent plan and stores the spec folder before the next wave starts (FR-020), so two sessions don't overwrite each other's rows.

## Complexity Tracking

| Item | Why | Simpler alternative rejected because |
| --- | --- | --- |
| Gates from `AGENTS.md` and records, not a constitution | The repository has no constitution | Borrowing another project's gates would be false |
| One new reference file | Both routes need the same workflow | Two inline copies drift (`872-test-guidance-split-by-reason-to-change`) |
