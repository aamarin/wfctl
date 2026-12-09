# Implementation Plan: PR descriptions lead with value and evidence

**Branch**: `1109-pr-value-evidence` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/1109-pr-value-evidence/spec.md`

## Summary

A PR description now opens with the problem, the value delivered, and anything
still unmet, and keeps engineering detail sized to the change. Four pieces of
work deliver it:

1. Both PR templates (the one wfctl ships and this repo's own) move to the
   seven-section order, and each optional section carries an
   `Omit this section when` line.
2. `opening-a-change` reads those markers, reports only the evidence the
   change produced, and sends each disclosure to its new section. The
   `test-planning` skill points its escalations and exemption claims at
   Validation, with Test Details as the fallback.
3. `wfctl check-body` counts a required disclosure only in text the reader can
   see, outside HTML comments and `<details>` blocks. One helper in
   `wfctl/_sections.py` produces that visible text, and `check_body_cmd` hands
   it to the five finders that search for disclosures.
4. `wfctl doctor` prints an informational line when
   `.github/pull_request_template.md` is byte-identical to one of the 8
   templates earlier releases shipped. The hashes live in a new module in the
   install package.

## Technical Context

**Language/Version**: Python 3.11+ (CI runs 3.11 and 3.13)
**Primary Dependencies**: `typer`, `rich`, standard library `hashlib` and `re`. No new dependency.
**Storage**: N/A. The hash list is a constant in the wheel, and nothing new is written to a repo.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the release note check, the import check (`wfctl verify`); then `uv run wfctl check config` and `uv run wfctl doctor` after `uv run wfctl install-skills`; walkthroughs of the installed skill.
**Target Platform**: Linux and macOS shells where wfctl runs; GitHub renders the PR body.
**Project Type**: CLI with a shipped skills bundle.
**Performance Goals**: `check-body` and `doctor` stay within their current run time. Hashing one file under 10 KB adds no measurable cost.
**Constraints**: `check-body` gains no new requirement beyond visibility (FR-013); the skill quotes no template heading (FR-018); a re-export from `wfctl/install` stays lazy (`contexts-are-packages`); minimal-complexity bias.
**Scale/Scope**: 2 templates, 2 skills plus 2 test-planning examples, 1 helper and 1 call site in `check-body`, 1 doctor reporter, 1 new module, about 9 test files touched.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`. The gates below come from
`AGENTS.md` and the accepted records, as recorded in Complexity Tracking.

- [x] Validation plan exists: the definition of done (`wfctl verify`'s five
      commands), `check config` for the template change, `doctor` after
      `install-skills`, and the cases in `test-plan.md`.
- [x] Complexity is justified: one helper, one reporter, and one constant
      module. No new abstraction, dependency, or file format.
- [x] Ownership is stated: wfctl owns the list of shipped template hashes,
      since each release carries the file and a repo can't tell stock from
      edited (`doctor-flags-stock-pr-template`). The repo's template owns the
      sections and which ones are optional (`template-marks-optional-sections`).
      `check-body` owns what counts as visible, since it already owns comment
      stripping in `_sections.py`.
- [x] Failing test first for every behavior change (`testing-policy`). The
      skill and template edits are agent-facing, so none of them claims the
      exemption.
- [x] Imports follow the Context Map: `cli.py` is wiring and imports the
      install package, never `wfctl/install/_pr_template.py` directly.
- [x] Every change carries a release note: `changes/1109.change.md`.

Post-design re-check: all gates still pass. Phase 1 added no state and no
new dependency.

## Project Structure

### Documentation (this feature)

```text
specs/1109-pr-value-evidence/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── check-body-visibility.md
│   ├── doctor-template-line.md
│   └── template-sections.md
├── test-plan.md
└── tasks.md             # /speckit.tasks writes it
```

### Source Code (repository root)

```text
.github/pull_request_template.md                      # this repo's template, rewritten
wfctl/agents/configs/github/.github/pull_request_template.md   # shipped template, rewritten
wfctl/agents/skills/opening-a-change/SKILL.md          # Step 3, Step 4, disclosure routing
wfctl/agents/skills/test-planning/references/plan-contract.md  # Validation, then Test Details
wfctl/agents/skills/test-planning/examples/non-behavioral-edit.md
wfctl/agents/skills/test-planning/examples/cross-boundary-feature.md
wfctl/_sections.py                                     # visible() helper
wfctl/cli.py                                           # check_body_cmd passes visible text; doctor calls the reporter
wfctl/install/_pr_template.py                          # new: shipped hashes and the stock check
wfctl/install/__init__.py                              # lazy re-export
changes/1109.change.md

tests/test_sections.py (or the file that holds _sections tests)
tests/test_check_body*.py                              # visibility cases per finder
tests/test_install_config.py                           # template order, markers, hash list
tests/test_doctor*.py                                  # the four template states
tests/test_skill_cross_references.py, test_shape.py, test_panel_stays_out_of_the_body.py,
tests/test_testing_review_skill.py, test_testing_review_post_code.py,
tests/test_test_planning_skill.py                      # section names updated
```

**Structure Decision**: Everything lands in existing modules except
`wfctl/install/_pr_template.py`, which keeps the hash list inside the install
and drift context that owns `install-config`. Tasks find the exact test file
names with `grep`.

## Complexity Tracking

| Item | Why | Simpler alternative rejected because |
| --- | --- | --- |
| Gates taken from `AGENTS.md` and records instead of a constitution | The repo has no constitution | Borrowing another project's gates would check rules this repo never made |
| A new module for 9 hashes | `cli.py` is wiring, and the install context owns what `install-config` shipped | A constant in `cli.py` puts install knowledge in wiring, and the import check can't see it there |

## Notes carried from clarify

- `testing-policy.md` was amended and accepted on 2026-12-09. It asks for an
  exemption claim in the PR body's validation or testing section and names no
  heading. Three other accepted records still mention `Test Details` when
  describing where testing evidence ends up
  (`implementation-evidence-in-test-plan`,
  `implementation-evidence-below-planned-part`, `test-plan-in-spec-folder`).
  They describe history and set no heading requirement, so this branch leaves
  them unchanged and the PR body names them for the maintainer.
- `design.md` § Not Doing lists testing policy changes as excluded. The
  amendment changed only where the claim is written, at the maintainer's
  request, and the PR body says so.

- The three example bodies (SC-005) stay in the spec folder under
  `examples/`, where the maintainer reads them at the PR. They aren't
  committed as skill examples, since the skill already carries the
  conditional-reporting table and a fourth example file adds upkeep without a
  reader who needs it. This answers design.md's open question.

## Design records

Design records: none — design.md records no level-3 decision.
