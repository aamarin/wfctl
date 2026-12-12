Implementation complete: 2026-12-10

## Tasks at completion

~~~~markdown
# Tasks: The session restart runs the command it sends, or says why it can't

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/restart-notices.md`, `quickstart.md`, `test-plan.md` in this folder, and `docs/architecture/design/1107-restart-checks-end-refusal-first.md`
**Prerequisites**: none beyond this branch

**Tests**: required. `testing-policy.md` asks for a failing test committed before the code for each new behavior, so every test task below comes before its code and is seen failing first.

**Organization**: one phase per user story, in priority order. User Stories 1 and 3 don't depend on the real-pane walkthrough, and User Story 2 does.

## Format: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [x] T001 Add the release note with `uv run towncrier create 1107.fix.md --content "…"` in `changes/1107.fix.md`, verified by `wfctl verify --light`'s release-note check

## Phase 2: Foundational

**Purpose**: the shared predicate both `wfctl end` and the hook use (FR-004).

- [x] T002 [US1] [O5, O16] Write failing tests in `tests/test_session_is_open.py`: C4 builds a real event log for each of `none`, `other`, `self`, and `unknown` (including a recorded `start` with no identity) and asserts `wfctl end` exits 1 for the first two and 0 for the last two, and C14 asserts `_NO_SESSION` for no `start` and `_HELD_ELSEWHERE` for another holder, each with exit 1. Run `uv run pytest -q tests/test_session_is_open.py` and confirm the new `end_refuses` import fails
- [x] T003 [US1] Add `end_refuses(holder: str) -> bool` to `wfctl/session/_session.py`, export it from `wfctl/session/__init__.py`'s lazy table, and make `end_cmd` in `wfctl/cli.py` keep its early `session_started` exit, then refuse through `end_refuses(report.session_holder)`. Verify with T002's tests and `uv run python .github/scripts/check_imports.py`

**Checkpoint**: `wfctl end` refuses through one predicate, and C4's `end` half and C14 pass.

## Phase 3: User Story 1 - A restart that can't finish never starts, and says why (Priority: P1) 🎯 MVP

**Goal**: over the threshold, the hook types nothing into a conversation `wfctl end` would refuse, and shows one notice.

**Independent Test**: C5 through `run_hook`, then walkthrough C9 in a real pane.

**Verification**:

- Automated: `uv run pytest -q tests/test_restart_decide.py tests/test_restart_hook_cli.py tests/test_session_is_open.py`
- Manual: walkthrough C9 from `quickstart.md`
- Evidence: the `hold-session` notice in the pane, one `session-restart` event with `decision: hold-session`, and no `session-restart-send` after it

### Tests for User Story 1

- [x] T004 [P] [US1] [O1, O2, O7, O17] Write failing test C1 in `tests/test_restart_decide.py`: `decide` with `find_holder` returning `"other"` and `"none"` (parametrized) returns `hold-session` with no texts, and `message` returns the contract's `hold-session` string
- [x] T005 [P] [US1] [O3] Write test C2 in `tests/test_restart_decide.py`: `find_holder` returning `"self"` and `"unknown"` returns `end` with `/end-session restart`
- [x] T006 [P] [US1] [O4] Write failing test C3 in `tests/test_restart_decide.py`: after a recorded `hold-session` with the relation still refused, the next reply end decides nothing
- [x] T007 [P] [US1] [O14] Write failing test C11 in `tests/test_restart_decide.py`: `"other"` with one outstanding child returns `hold-session`, not `hold-children`
- [x] T008 [P] [US1] [O15] Write failing test C12 in `tests/test_restart_decide.py`: after a recorded `hold-session`, `find_holder` returning `"self"` returns `end`
- [x] T009 [US1] [O5] Extend C4 in `tests/test_session_is_open.py` with the hook half: `decide` with each of the four relations returns `hold-session` for `none` and `other` and `end` for `self` and `unknown`
- [x] T010 [US1] [O6, O7, O13, O19] Write failing test C5 in `tests/test_restart_hook_cli.py`: parametrized `run_hook` over one state folder with fake `spawn` and handle lookup, recording every subprocess call and appended event. The rows are: another holder with the payload's `session_id` equal to the holder; no `start`; this identity's own `end`; matching `WFCTL_SESSION_ID`; no identity variable; matching `CLAUDE_CODE_SESSION_ID` under `WFCTL_AGENT=claude`. Assert the first three print the notice once across two calls, append one `hold-session`, and spawn nothing. Assert the last three spawn `/end-session restart`. Assert that no row appends a `start` or `end` event, and that no subprocess runs except `git rev-parse` and the `workmux list` lookup
- [x] T011 [US1] Update the existing `decide` calls in `tests/test_restart_decide.py` to pass `find_holder=lambda: "self"`, keeping their expected decisions, and confirm with `uv run pytest -q tests/test_restart_decide.py` that only the new tests fail

### Implementation for User Story 1

- [x] T012 [US1] Add `HOLD_SESSION = "hold-session"` and the `find_holder` parameter to `decide` in `wfctl/session/_restart.py`. Put the check first on the begin branch, before `find_children`: if `end_refuses(find_holder())`, return nothing when a `hold-session` is already decided for the session, else `hold-session`. Verify with T004 to T009
- [x] T013 [US1] Add the `hold-session` notice to `message` in `wfctl/session/_restart.py`, word for word from `contracts/restart-notices.md`. Verify with T004
- [x] T014 [US1] In `run_hook` in `wfctl/session/_restart.py`, build `find_holder` from `session_open_for(state_dir, presented_identity(environ.get("WFCTL_SESSION_ID"), environ), branch)`, and add `wfctl.session._session` to the module docstring's import list. Verify with T010 and `uv run python .github/scripts/check_imports.py`
- [x] T015 [US1] [O11] Run walkthrough C9 from `quickstart.md` in a scratch pane, or ask the user to if the host refuses to start one, and record the result under `Implementation` in `test-plan.md`

**Checkpoint**: User Story 1 works on its own and is the MVP.

## Phase 4: User Story 3 - A restart that stalls for another reason says what to type (Priority: P3)

**Goal**: the `hold` notice names `/end-session restart` and `/clear`.

**Independent Test**: C6.

**Verification**:

- Automated: `uv run pytest -q tests/test_restart_decide.py tests/test_restart_hook_cli.py`
- Evidence: the contract's `hold` string in both tests

- [x] T016 [US3] [O8, O17] Write failing test C6 in `tests/test_restart_decide.py`, and update the `hold` string in `test_each_reporting_decision_has_its_contract_text` and in `tests/test_restart_hook_cli.py::test_each_report_is_one_system_message_and_starts_nothing` to the contract's new string
- [x] T017 [US3] Change the `hold` notice in `message` in `wfctl/session/_restart.py` to the contract's string. Verify with T016

## Phase 5: User Story 2 - The pane runs exactly the command the restart typed (Priority: P2)

**Goal**: each text reaches the pane in a form the slash-command menu can't change, still through `workmux send`.

**Independent Test**: walkthrough C8, then C7.

**Verification**:

- Manual: walkthrough C8 from `quickstart.md`, five full restart cycles for each candidate in `research.md` R3
- Automated: `uv run pytest -q tests/test_restart_send.py`
- Evidence: what the pane ran in each cycle, recorded under `Implementation` in `test-plan.md`

- [x] T018 [US2] [O10] Run walkthrough C8 from `quickstart.md` for the candidates in `research.md` R3, in order, and record what the pane ran for each cycle. If the host refuses to start a pane, ask the user to run it. If no candidate passes 5 out of 5, stop this phase, and file the gap as a follow-up issue (spec Clarifications)
- [x] T019 [US2] [O9] Deferred to #1123, since no delivery passed C8. Write failing test C7 in `tests/test_restart_send.py`: a plan with the three texts produces three `workmux` calls with the delivery T018 picked, each starting `send <handle>` and carrying its text, and nothing else runs. If the delivery moves the text from `argv[2]`, update `test_each_send_is_recorded_in_order_with_its_exit` to find it in the arguments
- [x] T020 [US2] Deferred to #1123, since no delivery passed C8. Change `_send` in `wfctl/session/_restart_send.py` to the delivery T018 picked. Verify with T019 and `tests/test_restart_send.py`

## Phase 6: Polish

- [x] T021 [P] [O18] Read `wfctl/agents/skills/end-session/SKILL.md` § "When the input is `restart`" against `contracts/restart-notices.md` and the delivery T018 picked (C16). If it needs an edit, make it, run `uv run wfctl install-skills`, and exercise `/end-session restart`
- [x] T022 [P] Add the `hold-session` notice to the Stop hook row in `docs/reference.md`, verified by reading the row against `contracts/restart-notices.md`
- [x] T023 Run `wfctl verify --light`, then fill the `Implementation` section of `test-plan.md` with the coverage gap analysis from `.agents/skills/test-planning/references/implementing-the-plan.md`

## Dependencies & Execution Order

- Phase 1 has no dependencies.
- Phase 2 blocks Phase 3, since the hook calls `end_refuses`.
- Phase 4 depends only on Phase 1 and can run beside Phase 3. Both edit `message`, so do them one after the other in practice.
- Phase 5 depends on T018. It can start any time, but it ships only if a delivery passes.
- Phase 6 follows whichever of Phases 3 to 5 land.

## Parallel Opportunities

- T004 to T008 write separate tests in one file and can be drafted together.
- T021 and T022 touch different files.

## Implementation Strategy

1. MVP: Phases 1 to 3, User Story 1, which is the silent stall the handoff ranks first.
2. Add Phase 4, which is a one-string change.
3. Run T018. If a delivery passes, finish Phase 5, and the PR closes #1107. Otherwise the PR references #1107 and names the follow-up issue.
~~~~
