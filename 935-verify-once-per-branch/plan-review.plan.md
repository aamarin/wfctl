# Implementation Plan: Run the full test suite once per branch

**Branch**: `935-verify-once-per-branch` | **Date**: 2026-12-02 | **Spec**: `spec.md` in this folder
**Input**: Feature specification from `spec.md` in this folder, `design.md`, and the four #935 records.

## Summary

A repository declares a light command list, `verify_light`, beside `verify` in
`wfctl.json`. `wfctl verify --light` runs it and writes `verify-light.json`,
while `wfctl verify` keeps writing `verify.json`. Either pass at HEAD completes
`implement`, so a review fix needs only a light run.

Once every review group has reviewed HEAD, a new `full-verify` substep under
`review` asks for one full run through a new `/full-verify` command, and
`pre-open` waits behind it. When the tracker reports an open PR, a light pass is
enough, since CI runs the full suite on every push. `check-body` holds a branch
that reaches the PR with only a light pass.

This repository declares its own light list, which runs a new
`changed_tests.py` script that picks tests by file name, plus `ruff`, `mypy`,
and the two check scripts.

## Technical Context

**Language/Version**: Python 3.11+, tested on 3.11 and 3.13 in CI
**Primary Dependencies**: `typer` and `rich`, already in use, and no new dependency
**Storage**: JSON files in the branch's state dir (`verify.json`, the new `verify-light.json`) and the `events.jsonl` log
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl check config`, `uv run wfctl install-skills` and `uv run wfctl doctor`
**Target Platform**: Linux and macOS shells where wfctl runs
**Project Type**: CLI, with skills and commands shipped as package data
**Performance Goals**: A light run after a skill-text fix finishes in under a minute in this repository (SC-002). `wfctl status` makes no tracker call before review is done (FR-010a). Once review is done and only a light pass is at HEAD, each command that builds the report can wait up to the tracker read's 15-second timeout (`research.md` R5).
**Constraints**: `tests/conftest.py` stays untouched (#936). Modules stay where they are, since #768 moves them later. `speckit-implement/SKILL.md` stays unedited (`vendor-upstream-skills`). Minimal-complexity bias.
**Scale/Scope**: Five user stories, 19 functional requirements, about 8 source files, 5 skill or command files, 1 new script, and their tests

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates come from
`AGENTS.md`'s definition of done and the accepted records that `wfctl arch
context` prints for this branch's three contexts. Complexity Tracking records
the substitution.

- [x] Validation plan exists: the three commands in `AGENTS.md`, `wfctl check
      config` after editing `wfctl.json`, `install-skills` and `doctor` for the
      skill changes, the tests named per story below, and the two-round run in
      `quickstart.md`.
- [x] Complexity is justified: the change adds one record file, one substep,
      one command file, and one script. Each comes from a decision recorded in
      `design/935-verify-kinds-in-separate-records`,
      `design/935-light-list-matches-test-names`, or the clarify session, and
      `research.md` R1 explains why the substep needs its own command.
- [x] Ownership is stated: wfctl writes which kind passed and at which commit
      (`light-verify-between-review-rounds`). The repository chooses what a
      light run checks (the same record). The tracker says whether a PR is
      open, and wfctl asks for a full run when the tracker can't answer
      (`open-pr-ends-local-full-verify`).
- [x] `wfctl-runs-the-verification`: only `wfctl verify` writes either record,
      and the kind comes from the list it ran, never from the agent.
- [x] `change-carries-release-note`: the branch commits `changes/935.addition.md`.
- [x] `testing-policy`: each behavior change commits a failing test before the
      code that makes it pass.
- [x] `contexts-are-packages`: `_evidence` imports only `wfctl.tracker`, which
      is shared, and adds no new import between contexts.
- [x] `review-step-reads-guard-state`: `review`'s own reading doesn't change.
      The substep is evaluated only after it, so the guard and the step still
      agree on when review is done.
- [x] `settings-edit-asks-first`: the new command file adds no permission rule
      and no hook.
- [x] `readiness-is-not-a-step-state` (proposed, and cited by the `facts()`
      docstring): the definition of done fact keeps its two owners, the config
      and the records, and reads no step state or tracker answer
      (`research.md` R7). The `full-verify` row says what the PR still needs.

Re-check after Phase 1: still passes. `research.md` R1 changed the next command
from the bare `wfctl verify` to `/full-verify`, and `spec.md` Story 2 and FR-007
are amended to match. After the first plan review, FR-007, FR-009, FR-013,
FR-014, and FR-017 were amended too, and the two level-2 records, the
`935-verify-kinds-in-separate-records` design record, and `design.md` were
brought in line with the plan.

## Design records read

Design records: 2 listed in design.md

- docs/architecture/design/935-verify-kinds-in-separate-records.md
- docs/architecture/design/935-light-list-matches-test-names.md

The plan also follows two proposed level-2 records,
`docs/architecture/light-verify-between-review-rounds.md` and
`docs/architecture/open-pr-ends-local-full-verify.md`. Both wait on the user's
`wfctl arch accept` before the PR.

## Project Structure

### Documentation (this feature)

```text
<spec root>/935-verify-once-per-branch/
├── spec.md
├── design.md
├── plan.md              # this file
├── research.md          # R1 - R16
├── data-model.md        # the key, two records, the event, Evidence fields, the substep table
├── quickstart.md        # the manual run
├── contracts/cli.md     # output text that tests pin
├── scans/clarify.md
└── tasks.md             # /speckit.tasks writes it next
```

### Source Code (repository root)

```text
wfctl/
├── _verify.py              # load_light_config, LIGHT_RECORD_NAME, perform(light=…), kind on the event, the notice
├── _evidence.py            # _record_block, verification_block (either pass), full_verification_block,
│                           #   full_verify reader, Evidence fields, build_evidence tracker read,
│                           #   fact_definition_of_done
├── _pipeline.py            # SubStep("full-verify") under review, verify_command routing
├── cli.py                  # verify --light, check config notice and problems, check-body's finding
├── evidence/_timings.py    # kind split, Verify (full) and Verify (light) blocks
└── agents/
    ├── commands/full-verify.md          # new
    ├── commands/speckit.implement.md    # step 9c runs --light first
    └── skills/
        ├── pre-open/SKILL.md
        ├── opening-a-change/SKILL.md
        └── fanning-out-code-review/SKILL.md

.github/scripts/changed_tests.py   # new
wfctl.json                         # verify_light
changes/935.addition.md            # release note

tests/
├── test_verify.py                 # --light, empty list, missing key, malformed, event kind
├── test_verify_light_records.py   # new: the two records, implement and full-verify readers, stale rules
├── test_full_verify_pass.py       # new: substep order, routing, open PR, tracker not called early
├── test_status_facts.py           # definition of done text
├── test_timings.py                # kind split, old events read as full
├── test_shape.py                  # check-body: light-only finding, open-PR exemption, failed full run
├── test_change_config.py          # check config notice, malformed key, light list with no verify
├── test_changed_tests.py          # new: the five rules and --dry-run
├── test_pipeline_commands.py      # expected step table gains the substep
└── test_pipeline_needs_person.py  # the pinned set of pass names gains full-verify
```

**Structure Decision**: The change edits existing modules in place and adds no
module under `wfctl/`, since #768 moves `_verify.py`, `_evidence.py`, and
`_pipeline.py` into their packages later. New tests go in new files where a
story has no natural home, so the tests that already exist stay readable.

`tests/pipeline_payload_snapshot.json` pins each step's fields, not its
substeps, so it changes only if a snapshot case reaches a finished review. The
first run of `tests/test_pipeline_payload_snapshot.py` shows whether one does.

### Delivery order

1. Story 4 first, because the config key, the loader, the notice, and `--light`
   with an empty or missing key need no record changes.
2. Story 1: the light record, `verification_block` accepting either pass, and
   `implement` routing to `--light`.
3. Story 2: `full_verification_block`, the substep, `/full-verify`, `check-body`,
   and the definition of done row.
4. Story 3: the tracker read in `build_evidence` and `check-body`.
5. `timings` and the event kind (FR-005, FR-016).
6. Story 5: `changed_tests.py`, its tests, and this repository's
   `verify_light`.
7. Skill and command text (FR-017), then `install-skills`, `doctor`, and the
   quickstart run.

## Complexity Tracking

| Item | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records, not from a constitution | The repository has no `.specify/memory/constitution.md` | A gate with no source is decorative |
| A second record file, `verify-light.json` | A light run at the same commit must not erase the full pass the PR needs | One file with a `kind` field loses the full pass (`design/935-verify-kinds-in-separate-records`) |
| A new `/full-verify` command file | A built-in substep's command has to be a shipped slash command that an unattended loop can run | The bare `wfctl verify` fails `test_pipeline_commands.py` and can't be emitted as `EXECUTE_COMMAND` (R1) |
