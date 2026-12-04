# Implementation Plan: The pre-open step runs the import check

**Branch**: `810-pre-open-import-check` | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/810-pre-open-import-check/spec.md`

## Summary

`wfctl pre-open` gains two checks, `import-rules` and `import-approval`. Both
read `.github/scripts/check_imports.py` from the trunk ref the step already
uses, write it to a temporary file, and run it with `python -I` on the
branch's tree. The rule check reports a failure as a problem to fix. The
approval check runs `--json` first, so a git failure becomes an error, and
runs the plain approval mode only when there are additions, so an approved
widening finds nothing and an unapproved one becomes a problem that needs a
person (`810-import-check-existing-flags.md`). The "needs a person" trailer
changes to "ask the user about each one", and the `pre-open` skill says what
to do with each import problem.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: standard library only in the new module (`json`, `subprocess`, `sys`, `tempfile`, `pathlib`), since `_pre_open.py` imports it at its top level and the worktree guard imports `_pre_open.py` before every shell command
**Storage**: the existing `pre-open.json` result in the branch's state dir. Its shape doesn't change, and only the `checks` list gains two names
**Testing**: `uv run pytest -q`, with new tests in `tests/test_pre_open.py` that put the real script, the domain page, and a baseline on the fixture's `main`, as `imports_repo` in `tests/test_review_notes.py` does
**Target Platform**: wherever wfctl runs (Linux, macOS)
**Project Type**: CLI
**Performance Goals**: the two checks add under 2 seconds to `wfctl pre-open` on this repository (measured at 0.63s for both modes)
**Constraints**: no change to `check_imports.py`, `.github/workflows/review.yml`, or what `wfctl arch approve-imports` does; no change to `wfctl/_pipeline.py`, which #946 is editing; minimal-complexity bias
**Scale/Scope**: one new module of about 120 lines, one constant moved, one trailer string, one skill section, about 12 tests

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` (Definition of done, Imports and the Context Map) and the
accepted records `wfctl arch context` printed.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl verify` (which runs the branch's import check over the new module), and `uv run wfctl install-skills` followed by reading the installed `pre-open` skill. The cases are in `test-plan.md`.
- [x] Complexity is justified: one module and two check functions. The two-pass approval run costs one extra 0.08s call, and it is the only way to tell a git failure from a widening without changing the script (`810-import-check-existing-flags.md`).
- [x] Ownership is stated: the trunk's copy of the import check decides what pre-open reports about imports, and wfctl decides which checks pre-open runs (`pre-open-runs-trunk-import-check.md`). The branch's copy can't decide, since the agent can edit it.
- [x] `contexts-are-packages`: the new module is `wfctl/evidence/_import_check.py`, inside the evidence package. `_review_notes.py`, a flat evidence module, reads the shared path through the `wfctl.evidence` package's lazy exports, never the module.
- [x] `change-carries-release-note`: `changes/810.addition.md`.
- [x] `testing-policy`: each behavior gets a failing test before the code that makes it pass.
- [x] `pre-open-is-pipeline-step`: the checks are entries in `CHECKS`, and the step reads the recorded result, never the agent's report.

## Project Structure

### Documentation (this feature)

```text
specs/810-pre-open-import-check/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── pre-open-output.md
├── scans/
│   └── clarify.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── evidence/
│   ├── __init__.py          # lazy export of IMPORT_CHECK_SCRIPT
│   ├── _import_check.py     # NEW: import_rules(), import_approval(), IMPORT_CHECK_SCRIPT
│   └── _pre_open.py         # CHECKS gains the two entries
├── _review_notes.py         # _CHECK replaced by IMPORT_CHECK_SCRIPT
├── cli.py                   # _pre_open_report trailer
└── agents/skills/pre-open/SKILL.md   # what to do with each import problem

tests/
├── test_pre_open.py         # new cases C1 - C7, C13, C15; updated C8 and the `checks` assertion
└── test_review_notes.py     # unchanged, C14

changes/810.addition.md
```

**Structure Decision**: a new module beside `_pre_open.py` in the evidence
package. Each check is a function with the `Check` signature, so adding them
is two entries in `CHECKS`, as #809 designed. The module loads only the
standard library at its top level, since `_pre_open.py` imports it at its own
top level to build `CHECKS`.

## Complexity Tracking

No gate is violated. The constitution's gates are replaced by the
`AGENTS.md` and record gates above, since the repository has no constitution.
