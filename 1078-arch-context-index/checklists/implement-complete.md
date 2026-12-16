Implementation complete: 2026-12-13

## Tasks at completion

~~~~markdown
# Tasks: Session start prints an index of the records

**Input**: `spec.md`, `plan.md`, `data-model.md`, `contracts/arch-context-index.md`, `test-plan.md`
**Design records**: none at level 3. Level 2: `docs/architecture/session-start-loads-record-index.md`.

Each test task is committed failing before the task that makes it pass, as `testing-policy` asks.

## Phase 1: Setup

- [x] T001 Add the release note `changes/1078.change.md` with `uv run towncrier create`; verify with `uv run python .github/scripts/check_release_note.py` or `wfctl verify --light`

## Phase 2: Foundational (the predicate and the title)

- [x] T002 [O10] Write a failing test in tests/test_contexts.py that `binds_every_change` agrees with `select` for records with no `governs`, a listed `governs`, an unlisted known `governs`, an unknown `governs`, a mixed listed-and-unknown `governs`, and no name list; verify with `uv run pytest -q tests/test_contexts.py`
- [x] T003 Add `binds_every_change(names, record)` to wfctl/arch/_contexts.py, make `select` call it, and re-export it from wfctl/arch/__init__.py; verify with `uv run pytest -q tests/test_contexts.py`
- [x] T004 [O7] Write a failing test in tests/test_arch_records.py that `title` returns the first `# ` heading, skips a `# ` line inside a fence, and returns "" with no heading; verify with `uv run pytest -q tests/test_arch_records.py`
- [x] T005 Add `title(record)` to wfctl/arch/_records.py using `_unfenced`, and re-export it from wfctl/arch/__init__.py; verify with the test from T004

## Phase 3: User Story 1, `--index` (P1)

- [x] T006 [US1] [O1, O2, O3] Write failing tests in tests/test_remaining_commands.py: with `--index`, a record with no `governs` and one naming an unknown context print their decisions, and a governed record prints exactly `<slug> (<ctx>, <ctx>)` then `  <title>`, with no decision text; verify with `uv run pytest -q tests/test_remaining_commands.py -k index`
- [x] T007 [US1] [O4, O9, O15] Write a failing parametrized test in tests/test_remaining_commands.py over no `design.md`, a listed context, an unknown context, and `--all`: the slug sequence `--index` prints equals the default form's slug sequence, and the lines outside the record entries match; verify with `uv run pytest -q tests/test_remaining_commands.py -k index`
- [x] T008 [US1] [O5] Write a failing test in tests/test_remaining_commands.py that `--index` without a name list prints byte-identical output to the default form; verify with `uv run pytest -q tests/test_remaining_commands.py -k index`
- [x] T009 [US1] [O6, O14] Write failing tests in tests/test_remaining_commands.py: with only governed records the first lead line is absent; with only ungoverned records neither lead line prints; the second lead line reads as the spec's Clarifications give it and names `wfctl arch context`; verify with `uv run pytest -q tests/test_remaining_commands.py -k index`
- [x] T010 [US1] [O7] Write failing tests in tests/test_remaining_commands.py: a governed record with no title prints its slug and contexts alone; a title with `[brackets]` prints literally; `--index` with no accepted records prints the default form's empty text; verify with `uv run pytest -q tests/test_remaining_commands.py -k index`
- [x] T011 [US1] Add `--index` to `arch_context_cmd` in wfctl/cli.py: move the full-entry print into a helper, read `_arch.names(root)`, split `selection.records` with `binds_every_change` keeping order, print the lead lines with `soft_wrap=True`, and escape every record value; verify with `uv run pytest -q tests/test_remaining_commands.py tests/test_contexts.py`

## Phase 4: User Story 2, the default form unchanged (P1)

- [x] T012 [US2] Run the existing `test_arch_context_*` tests unchanged and diff the default output on this branch before and after T011; verify with `uv run pytest -q tests/test_remaining_commands.py -k arch_context`

## Phase 5: User Story 3, start-session (P2)

- [x] T013 [US3] [O11] Write a failing test in tests/test_start_session_commands.py that step 2 of wfctl/agents/skills/start-session/SKILL.md runs `wfctl arch context --index`; verify with `uv run pytest -q tests/test_start_session_commands.py`
- [x] T014 [US3] Edit step 2 of wfctl/agents/skills/start-session/SKILL.md to run `--index` and say what the two forms mean, and add the reason to wfctl/agents/skills/start-session/references/rationale.md; verify with `uv run pytest -q tests/test_start_session_commands.py tests/test_skill_cross_references.py`
- [x] T015 [US3] [O17] Run `uv run wfctl install-skills --prune --yes --agent claude`, read step 2 of .claude/skills/start-session/SKILL.md, run the command it names, and check each claim in the step against the output; record the result in test-plan.md `Implementation`

## Phase 6: Polish and validation

- [x] T016 [O16] Describe `--index` in docs/reference.md's `arch context` section, and read it against `uv run wfctl arch context --help`
- [x] T017 [O13] Measure both forms on this branch with and without a `Contexts` line, against SC-001's 14,000-character target for the record entries; record the figures in test-plan.md `Implementation`
- [x] T018 [O12] Give fresh agents two historical tasks with each output and compare the records they name; record the result in test-plan.md `Implementation`
- [x] T019 Run the coverage gap analysis over the changed lines and record `Implementation`'s `Coverage`, `Case evidence`, and `Gaps` in test-plan.md
- [ ] T020 Run `uv run wfctl verify` and `uv run wfctl doctor`; verify both pass
~~~~
