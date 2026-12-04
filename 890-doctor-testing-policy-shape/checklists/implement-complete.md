Implementation complete: 2026-12-04

## Tasks at completion

~~~~markdown
# Tasks: doctor and accept report a testing policy that isn't shaped like one

**Input**: `design.md`, `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md` in this folder.
**Design records**: `design.md` lists none; the level-2 and level-3 answers are `wfctl arch none` and `wfctl step none` for `architecture-records`.
**Tests**: required. The accepted `testing-policy` asks for a failing test before the code, so each test task runs before its implementation task and is seen failing.

## Format: `[ID] [P?] [Story] [Obligations] Description`

## Phase 1: Foundational

- [x] T001 [O1, O2, O3, O4, O5, O10, O11, O14, O16] Write unit tests C1, C2, C3, C4, C5, C11, C12, C16, C20 for `policy_shape_problems` in tests/test_arch_records.py; verify with `uv run pytest tests/test_arch_records.py -q` failing on the missing name
- [x] T002 Add `POLICY_PREFIX`, `POLICY_KEYS`, and `policy_shape_problems(record) -> list[Refusal]` to wfctl/arch/_records.py, reading frontmatter with `_frontmatter` and sections with `_section_bounds`, and export all three from wfctl/arch/__init__.py (TYPE_CHECKING block, `_LAZY`, `__all__`); verify with `uv run pytest tests/test_arch_records.py -q`
- [x] T003 Checkpoint: `uv run ruff check wfctl/ tests/` and `uv run mypy`

## Phase 2: User Story 1 - Doctor reports a malformed policy (Priority: P1)

- [x] T004 [US1] [O6, O16, O18] Write doctor tests C6, C7, C21 in tests/test_remaining_commands.py; verify with `uv run pytest tests/test_remaining_commands.py -q -k policy` failing
- [x] T005 [US1] Call `policy_shape_problems` from `validate` in wfctl/arch/_records.py, as a warning on a proposed record and an error on an accepted one, with the message `<problem> — <fix>`; verify with `uv run pytest tests/test_remaining_commands.py tests/test_arch_records.py -q`
- [x] T006 [US1] Checkpoint: `uv run wfctl doctor` on this repository prints nothing about `testing-policy`

## Phase 3: User Story 2 - Accept refuses a malformed policy (Priority: P1)

- [x] T007 [US2] [O7, O8, O13] Write accept tests C8, C9, C15 in tests/test_arch_accept_dry_run.py; verify with `uv run pytest tests/test_arch_accept_dry_run.py -q` failing
- [x] T008 [US2] [O15] Write unit test C17 for `accept_problems` in tests/test_arch_records.py; verify it fails
- [x] T009 [US2] Append each shape problem to `accept_blockers` in wfctl/arch/_records.py as `<problem>: <fix>`, after the existing blockers; verify with `uv run pytest tests/test_arch_accept_dry_run.py tests/test_arch_records.py -q`
- [x] T010 [US2] Replace the `"testing-policy"` literals in wfctl/cli.py (`_refuse_testing_policy` and the agent listing) with `_arch.POLICY_PREFIX`; verify with `uv run pytest tests/test_arch_agent_accept.py -q`
- [x] T011 [US2] [O17] Write test C19 in tests/test_arch_check.py showing `wfctl arch check` gives the same answer for a malformed committed policy as for a well-shaped one; verify with `uv run pytest tests/test_arch_check.py -q`

## Phase 4: The skill and wfctl agree

- [x] T012 [O9, O19] Change `_assert_policy_keys` and `_assert_scope_sections` in tests/test_testing_strategy_skill.py to assert `policy_shape_problems` is empty (C10), and write C18, which reads section 10 of wfctl/agents/skills/testing-strategy/SKILL.md and checks it names exactly `POLICY_KEYS` and the four section names; verify with `uv run pytest tests/test_testing_strategy_skill.py -q`

## Phase 5: Polish

- [x] T013 Write the release note with `uv run towncrier create 890.addition.md`; verify with `uv run wfctl verify --light`
- [x] T014 Checkpoint: `uv run wfctl verify --light` at HEAD and `uv run wfctl doctor` pass; the full `wfctl verify` runs once at `/full-verify`, after the review groups

## Dependencies

T001 → T002 → T003. T004 → T005, after T002. T007 and T008 → T009, after T002. T010 after T002. T011 any time after T002. T012 after T002. T013 and T014 last.
~~~~
