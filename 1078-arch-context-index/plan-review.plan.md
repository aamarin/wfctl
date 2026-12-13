# Implementation Plan: Session start prints an index of the records

**Branch**: `1078-arch-context-index` | **Date**: 2026-12-13 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/1078-arch-context-index/spec.md`

## Summary

`wfctl arch context --index` prints the records the default form selects, split
in two groups. Each record that binds every change prints its decision as
today. Every other record prints its slug, its `governs` contexts, and its
title. `start-session` step 2 runs the new form. The default output doesn't
change, so every skill that reads decisions from it keeps working.

The level-2 record is `docs/architecture/session-start-loads-record-index.md`,
accepted by the agent under auto-approve. `design.md` lists no level-3 records,
and the `brainstorm.software-design` claims for both contexts say why.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer`, `rich`, already in use; nothing new
**Storage**: N/A. The command reads the records and the domain page under the arch root.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `.github/scripts/check_imports.py`
**Target Platform**: the agent's shell, on Linux and macOS
**Project Type**: CLI
**Performance Goals**: On this repo's `main`, the record output for a branch with no `design.md` is 14,000 characters or fewer, against 28,500 today (SC-001)
**Constraints**: The default form's output is byte-identical to today's (FR-009). No new gate (handoff). `start-session` edits stay in step 2, since #434 changes the same report. `code-review`, `testing-review`, and end-session stay unedited, since #1167 and #354 own them. Minimal-complexity bias.
**Scale/Scope**: 72 accepted records today; one command, one skill step, one reference section

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`. The gates below come from
`AGENTS.md` and the accepted records, as Complexity Tracking records.

- [x] Validation plan exists: ruff, mypy, the import check, and the full test
      suite, plus the integration tests in `test-plan.md` C1 - C9 and the
      walkthroughs C10 - C12.
- [x] Complexity is justified: one predicate function, one title function, and
      one option. The predicate replaces the inline test in `select`, so the
      code has one copy of the rule rather than two.
- [x] Ownership is stated: wfctl decides which records print in full, from the
      `governs` field and the domain page, since the agent hasn't read what its
      work changes when the session starts. Each step's skill decides when the
      full decisions are read, since only the step knows its work is starting.
- [x] `contexts-are-packages`: the CLI imports the new functions from the
      `wfctl.arch` package, never from `_contexts` or `_records`.
- [x] `testing-policy`: each new case commits a failing test before its code.
- [x] `change-carries-release-note`: `changes/1078.change.md`.
- [x] `vendor-upstream-skills`: `start-session` is wfctl's own skill, not
      derived, so it's edited in place under `wfctl/agents/skills/`.
- [x] `layer-model`: skill edits go in `wfctl/agents/`, never `.agents/` or
      `.claude/`.

Re-checked after Phase 1: unchanged.

## Project Structure

### Documentation (this feature)

```text
specs/1078-arch-context-index/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── arch-context-index.md
├── test-plan.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── arch/
│   ├── __init__.py          # re-export binds_every_change and title
│   ├── _contexts.py         # binds_every_change; select calls it
│   └── _records.py          # title
├── cli.py                   # arch_context_cmd gains --index
└── agents/skills/start-session/
    ├── SKILL.md             # step 2 runs --index
    └── references/rationale.md   # why step 2 loads the index

docs/reference.md            # the arch context section
changes/1078.change.md

tests/
├── test_contexts.py               # C8
├── test_remaining_commands.py     # C1 - C6, C7 reused
└── test_start_session_commands.py # C9
```

**Structure Decision**: The predicate goes in `wfctl/arch/_contexts.py` beside
`select`, because it reads the domain page's name list, which is that module's
input. The title goes in `_records.py` beside `decision_text`, because both
read a record's body with `_unfenced`. The rendering stays in
`arch_context_cmd`, where the default rendering already is, and the loop body
moves into a helper so both forms print a full entry with the same code.

**Where the command reads the name list**: `arch_context_cmd` calls
`_arch.names(root)` itself and passes the result to `binds_every_change`. It
doesn't take the names from the selection, since `--all` selects with no names,
and `Selection` doesn't carry them. Reading the page once more costs one small
file read.

**How the entries print**: every value from a record, its slug, contexts, and
title, goes through rich's `escape`, as the slug does today. The second lead
line prints with `soft_wrap=True` as one line, like the footer lines, so the
terminal wraps it and the text stays as the spec's Clarifications give it.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates taken from `AGENTS.md` and the accepted records | The repo keeps its rules as records, not as a constitution | A gate with no source would be decorative |
