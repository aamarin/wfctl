Implementation complete: 2026-12-12

## Tasks at completion

~~~~markdown
# Tasks: Local review overrides

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`

Write each test task first, see it fail on an assertion, and commit it before the code that makes it pass, as `testing-policy.md` asks. Run tests with `uv run pytest -q <file>`.

## Phase 1: Setup

Nothing to set up. The feature adds no dependency.

## Phase 2: Foundational

The override file and the function that applies it. No command yet.

- [x] T001 [O2, O5, O22, O31] Write `tests/test_overrides.py`: a table over branch, clone, and committed values with each value's source, including a clone model with a branch count, and two agents at different scopes; counts 0, 1, 20, and 21; `-c 0` on one agent of a mixed group, with ids numbered again; an added agent; and a model-only override for an agent the group lacks
- [x] T002 [O24] In `tests/test_overrides.py`, add empty, malformed, wrong-typed, unknown-key, and wrong-version override files, and a group no list has
- [x] T003 [O29] In `tests/test_overrides.py`, check that every agent `install-skills` knows has a reviewer-model entry
- [x] T004 Add `wfctl/evidence/_overrides.py` (read, validate, locked atomic write, apply) and `requested_model` on `Reviewer` in `wfctl/_review_config.py`, with lazy exports in `wfctl/evidence/__init__.py`; verify with `tests/test_overrides.py` and `uv run python .github/scripts/check_imports.py`
- [x] T005 Validate the phase with `uv run pytest -q tests/test_overrides.py tests/test_review_config.py` and `uv run mypy` (merge gate)

## Phase 3: User Story 1, run reviews on a chosen model across one clone (P1)

**Goal**: a model set once reaches every worktree of the clone, and each reviewer starts on it.
**Independent Test**: set a model in one worktree, start a review in another, and check an unrelated clone is unaffected.
**Verification**: `tests/test_config_review_cli.py`, `tests/test_config_review_guard.py`, and the requested model walkthrough.

- [x] T006 [P] [US1] [O3, O4, O34] Write write-command tests in `tests/test_config_review_cli.py`: long and short flags, a main checkout with two linked worktrees and an unrelated clone, and the write output with its undo command and the hidden-value line
- [x] T007 [P] [US1] [O6, O8, O20, O21, O23, O28, O30, O32] In the same file, write one test per refusal in `contracts/cli.md`, including `-l` or `-b` alone; assert exit 1, the fix in the message, and an unchanged or absent file in each; add `codex` to a Claude group successfully, and refuse a command only the branch declares
- [x] T008 [P] [US1] [O13, O14, O15, O16] Write `tests/test_config_review_guard.py`, feeding the hook from a main checkout and a linked worktree: ask in default, accept-edits, and plan mode; refuse other modes, a missing mode, Bob Shell, every write flag in each spelling, and chained, piped, `env`, `uv run`, and `bash -c` forms; pass reads, quoted mentions, and a `cat` of the override file; refuse each file write in C15
- [x] T009 [US1] [O9, O10, O11, O25] Write tests in `tests/test_config_review_cli.py` that `review start`, `review groups`, and `relay` use the applied panel, that the start prints the `⚠` line and `model=` and records both, and that a later override leaves the record unchanged
- [x] T010 [US1] Add the `config` command group to `wfctl/cli.py` with every write flag, including `--branch`, `--count`, and `--unset`, with `_refuse_unprotected` and the terminal check; verify with T006 and T007
- [x] T011 [US1] Apply overrides in `_review_groups_or_exit` in `wfctl/cli.py`, and record `requested_model` and the override lines in `wfctl/_review.py`; verify with T009 and `tests/test_review_cli.py`
- [x] T012 [US1] Find config writes and override file writes in `wfctl/_review_gate.py`, and ask or refuse in `wfctl/guard/_hook.py`, with the new fast-path terms before the `/` exit; verify with T008 and `tests/test_guard_entry.py`
- [ ] T013 [US1] [O12] In `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, start each reviewer on its roster line's `model=`, and tell the user when the host can't set it; verify with `tests/test_review_fanout_skill.py` and the walkthrough in T027
- [x] T014 [US1] Validate the phase with `uv run pytest -q tests/test_config_review_cli.py tests/test_config_review_guard.py tests/test_review_cli.py` (merge gate)

## Phase 4: User Story 2, see the effective panel and where it comes from (P2)

**Goal**: read the panel and each value's source without changing anything.
**Independent Test**: run the read commands with and without overrides and compare the file's bytes.
**Verification**: `tests/test_config_review_cli.py`.

- [x] T015 [US2] [O1, O2] Write read tests: every group listed, one group by name, `--show-origin` and `-o`, and no write and no prompt, both with no override file and with one present
- [x] T016 [P] [US2] [O18] Write a help test: every option, its default and scopes, and why `--rounds` and a Codex model are refused
- [x] T017 [P] [US2] [O27] Write a completion test for the group argument, including a repository with no `review` key
- [x] T018 [US2] Add the read output, help text, and group completion to `wfctl/cli.py`; verify with T015, T016, and T017
- [x] T019 [US2] Validate the phase with `uv run pytest -q tests/test_config_review_cli.py` (merge gate)

## Phase 5: User Story 3, change counts per branch and restore the panel (P3)

**Goal**: override one branch, and remove overrides to get the committed panel back.
**Independent Test**: set both scopes, unset them one at a time, and compare the panel to the committed one.
**Verification**: `tests/test_config_review_cli.py`.

- [x] T020 [US3] [O7, O32] Write tests for `--unset` by group, by agent with `-a`, by scope, and with no group, and `-b` on a detached HEAD
- [x] T021 [US3] [O22, O24, O33] Write tests for a stored override that now gives 0 or 21 reviewers, a stale group whose named command removes it, an unreadable file on every command, and the `⚠` line, removal command, and run record for a count, a dropped agent, an added agent, and a branch override
- [x] T022 [US3] [O17] Write a test that `wfctl check reviews` and the guard require the same groups with an override present
- [x] T023 [US3] Add the count, dropped-agent, and added-agent warning lines and finish `--unset` in `wfctl/cli.py` and `wfctl/evidence/_overrides.py`; verify with T020, T021, and T022
- [x] T024 [US3] Validate the phase with `uv run pytest -q tests/test_config_review_cli.py tests/test_overrides.py` (merge gate)

## Phase 6: Polish

- [ ] T025 [P] [O19] Document the command and how to restore the committed panel in `docs/reference.md`; verify by following the steps
- [x] T026 [P] Add `changes/1154.addition.md` with `uv run towncrier create`; verify with `uv run wfctl verify --light`
- [ ] T027 [O12, O19] Run both walkthroughs in `quickstart.md` after `uv tool install --force` and `uv run wfctl install-skills`
- [ ] T028 Validate with `uv run wfctl verify`, then `uv run wfctl doctor` (merge gate)

## Dependencies

1. Phase 2 blocks every story.
2. US1 ships the writes and the guard together, so no write exists without its prompt.
3. US2 and US3 build on US1's command and can follow in either order.

## Parallel work

T006, T007, and T008 are independent test files or sections. T016 and T017 are too.

## Delivery

One PR. US1 alone isn't shippable without US3's `--unset`, since the user needs a way back.
~~~~
