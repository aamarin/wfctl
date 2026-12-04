# Implementation Plan: doctor and accept report a testing policy that isn't shaped like one

**Branch**: `890-doctor-testing-policy-shape` | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder.

## Summary

wfctl checks every proposed or accepted `testing-policy*` record against the
shape section 10 of the `testing-strategy` skill describes. One function in
`wfctl/arch/_records.py` returns a record's shape problems, each with its fix.
`validate` reports them to `wfctl doctor`, as warnings on a proposed record and
errors on an accepted one. `accept_blockers` adds them to the refusals that
`wfctl arch accept`, `check-accept`, the promotable listing, and the design gate
already read.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer` and `rich`, unchanged. No new dependency.
**Storage**: N/A. The check reads record files under the arch root and writes nothing.
**Testing**: `uv run pytest -q`, with unit tests in `tests/test_arch_records.py`
and CLI tests beside the existing doctor and accept tests.
**Target Platform**: Linux and macOS, wherever wfctl runs.
**Project Type**: CLI.
**Performance Goals**: None. The check is a line scan over files doctor already reads.
**Constraints**: The verdict matches the skill's section 10 on every record, and
minimal-complexity bias.
**Scale/Scope**: One function, two call sites, and their tests.

## Design records

`design.md` lists no level-3 record; its `Software design decisions` section
says why in one line, and `exceptions/` holds the `wfctl step none` answer for
`architecture-records`. The level-2 answer is `wfctl arch none` for the same
context. The accepted records this plan follows are
`records-hold-testing-policy`, which reserves the prefix, and
`a-rule-is-expressed-as-a-check`, which says to ship the rule as a check.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`, so the gates below come
from `AGENTS.md` and the accepted `testing-policy` record.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`,
      `uv run mypy`, and the cases in `test-plan.md`.
- [x] Complexity is justified: one function and one constant tuple, beside the
      checks they join. No new module, class, or dependency.
- [x] Ownership is stated: wfctl computes a record's shape problems, since the
      check has to give the same answer to doctor, accept, and the design gate.
      The skill keeps its own check on each run and doesn't call wfctl for it.
- [x] Failing test first (`testing-policy`): each `Fails before` case in
      `test-plan.md` is written and seen failing before the code.
- [x] Release note under `changes/` (`AGENTS.md`).
- [x] Import check: the logic stays inside `wfctl/arch/`. `cli.py` reads
      `POLICY_PREFIX` through the `wfctl.arch` package it already imports, so no
      new import crosses a context.

## Project Structure

### Documentation (this feature)

```text
890-doctor-testing-policy-shape/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/arch/_records.py           # POLICY_PREFIX, POLICY_KEYS, policy_shape_problems;
                                 # validate and accept_blockers call it
wfctl/arch/__init__.py           # export POLICY_PREFIX, POLICY_KEYS, and
                                 # policy_shape_problems (TYPE_CHECKING, _LAZY, __all__)
wfctl/cli.py                     # _refuse_testing_policy and the agent listing read
                                 # POLICY_PREFIX instead of the literal
tests/test_arch_records.py       # unit cases C1-C5, C11, C12, C16, C17, C20
tests/test_remaining_commands.py # doctor cases C6, C7, C21
tests/test_arch_accept_dry_run.py # accept cases C8, C9, C15
tests/test_arch_check.py         # C19, arch check unchanged
tests/test_testing_strategy_skill.py # C10 and C18, the skill against wfctl's check
changes/890.addition.md          # release note
```

**Structure Decision**: Everything stays in the `arch` package, where `validate`
and `accept_blockers` already live. `cli.py` changes only to read the prefix
from one place.

## Complexity Tracking

No gate is violated.
