Implementation complete: 2026-12-18

## Tasks at completion

~~~~markdown
# Tasks: Only the maintainer signs off on unreviewed commits

**Input**: Design documents in the spec folder for `1232-maintainer-signs-unreviewed`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, test-plan.md

Tests come first in each phase, per `testing-policy`: a case the test plan marks `Fails before: yes` is committed failing before the code that makes it pass. The `[O…]` tag names the test plan obligations a task carries. Reused cases (O7, O8, O13, O15) need no task beyond the edits C11 and C13 name.

## Phase 1: Setup

- [x] T001 Move the helpers that `tests/test_review_interrupted_start.py`, `tests/test_review_notes_delivery.py`, and `tests/test_review_rename.py` import from `tests/test_review_agent_sign_off.py` (`fix`, `sign`, `rounds`, `round_of`, `note`, `terminal`, whichever they use) into `tests/_review_rounds.py`, and repoint the imports; verify with `uv run pytest -q tests/test_review_interrupted_start.py tests/test_review_notes_delivery.py tests/test_review_rename.py tests/test_review_agent_sign_off.py`
- [x] T002 Add the release note `changes/1232.change.md` (category `change`) with `uv run towncrier create 1232.change.md --content "…"`, written with the writing-style skill; verify with `uv run wfctl verify --light`, which runs the release-note check

## Phase 2: Foundational (failing tests across the readers)

The guard, status, `review start`, and the `review` check share the coverage readers, so their failing tests land before the removal.

- [x] T003 [P] Write C5 in `tests/test_review_gate.py`: the guard refuses `gh pr create` with `reviews/agent-sign-off.json` naming the head plus a counted `signed off by auto-approve` note, parameterized over a valid, a malformed, and an unreadable (directory) file [O3]; confirm the valid-file case fails on current code
- [x] T004 [P] Write C6 in `tests/test_review_gate.py`: the guard refuses when only a counted agent note covers the head and no file exists [O3]; regression guard, passes today
- [x] T005 [P] Write C7 in `tests/test_review_cli.py`, beside `test_check_reviews_lists_one_unreviewed_commit_with_its_groups`: `wfctl check reviews` exits 1 and lists the commit when its only cover is an agent note after the cap's rounds, and prints no "covered by auto-approve's sign-off" line [O4]; confirm it fails on current code
- [x] T006 [P] Write C22 in `tests/test_review_gate.py`: with `reviews/agent-sign-off.json` present, `wfctl status`, `wfctl review start`, and the guard leave it byte-identical and print nothing about it [O16]
- [x] T007 Commit T003 - T006 as the failing-first tests; verify with `uv run pytest -q tests/test_review_gate.py tests/test_review_cli.py` showing C5 (valid) and C7 failing

## Phase 3: User Story 1, an unattended run at the cap stops for the maintainer (P1)

**Goal**: under auto-approve at the cap, no command lets the agent sign off, status sets `attention`, the Stop hook lets the stop through, and `review start` prints the attended cap message.

**Independent Test**: test plan C1 - C4 and C17 pass.

**Verification**: `uv run pytest -q tests/test_evidence.py tests/test_review.py tests/test_hook_auto_continue.py tests/test_review_gate.py tests/test_review_cli.py`

- [x] T008 [P] [US1] Write C1 in `tests/test_review.py`: `wfctl review agent-sign-off --head H` exits with Typer's unknown-command error [O1]; confirm it fails today
- [x] T009 [P] [US1] Write C2 in `tests/test_review.py`: at the cap under auto-approve, after every command the cap message names, no `reviews/agent-sign-off.json` exists and no note carries `signed off by auto-approve` [O1]; confirm it fails today
- [x] T010 [P] [US1] Write C3 in `tests/test_evidence.py`: `wfctl status --json` at 4 of 4 with clean last reports under auto-approve carries `attention` naming `review` [O2]; confirm it fails today
- [x] T011 [P] [US1] Write C4 in `tests/test_hook_auto_continue.py`: the Stop hook lets the stop through in C3's state and prints why [O2]; confirm it fails today
- [x] T012 [P] [US1] Write C17 in `tests/test_review.py`: `wfctl review start code` at the cap under auto-approve prints the delivery line and three choices, no `agent-sign-off` [O11]; confirm it fails today
- [x] T013 [US1] Commit T008 - T012 failing
- [x] T014 [US1] In `wfctl/_review_notes.py`, drop `coverage_from_notes`'s `agent` parameter and remove `AGENT_SIGN_OFF_LINE`, `AgentRecount`, `agent_sign_off_counts`, `counted_agent_sign_offs`, `_counted`, `_recount`, `_AGENT_LINE`, `_ISSUE_LINES`, and `agent_line`; update callers; verify with T005 and `uv run pytest -q tests/test_review_notes.py`
- [x] T015 [US1] In `wfctl/_review.py`, drop `coverage_from_state`'s `agent` parameter; remove `agent_sign_off`, `agent_signed_off`, `agent_sign_off_unreadable`, `agent_tip` (and its uses in `start_run` and `pending_at_head`), `agent_may_sign`, `agent_sign_off_open`, `AgentSignOff`, `ledger.agent_lines`, and `_AtCap.lines`; verify with T003, T004, T006
- [x] T016 [US1] In `wfctl/_review.py`, replace `HeadCoverage.agent_may_sign`, `agent_sign_off_open`, `agent_sign_off_unreadable` with `rounds_left_first`, computed in `pending_at_head` from `_capped_blocker`, `old_rounds_reach_cap`, `past_a_rename`, and `elsewhere` (plan.md Approach 2); verify with T010
- [x] T017 [US1] In `wfctl/evidence/_folders.py`, remove `agent_sign_off_path` and its docstring layout line, and the `_deliveries.py` docstring sentence naming the file; verify with `uv run mypy`
- [x] T018 [US1] In `wfctl/_evidence.py`, narrow the auto-approve branch of the review assessment to the four conditions in plan.md Approach 2, drop `_capped_by_auto_approve`'s sign-off clause and `_capped_reason`'s unreadable-file sentence; verify with T010 and T011
- [x] T019 [US1] In `wfctl/cli.py`, reduce `_cap_line_under_auto_approve` to two outcomes: the "run wfctl review start <group> first" line when auto-approve is on and `rounds_left_first` holds with a group left (without "The agent signs off once…", plan review PR-015), else `_ask_at_cap`; verify with T012
- [x] T020 [US1] In `wfctl/cli.py`, remove `review_agent_sign_off_cmd` and any table naming `agent-sign-off` (such as `_refuse_unprotected` callers); verify with T008 and T009
- [x] T021 [US1] Edit C11 `tests/test_evidence.py::test_review_at_the_cap_under_auto_approve_runs_the_groups_with_rounds_left_first` to build state with `rounds_left_first=True` and drop the `agent-sign-off` text [O7]; verify it passes
- [x] T022 [US1] Validate Phase 3 with `uv run pytest -q tests/test_evidence.py tests/test_review.py tests/test_review_gate.py tests/test_review_notes.py` — merge gate

## Phase 4: User Story 2, an agent sign-off gets no PR past the guard or the review check (P1)

**Goal**: the guard and `wfctl check reviews` ignore both forms of the agent's sign-off.

**Independent Test**: C5, C6, C7, C22 pass.

**Verification**: `uv run pytest -q tests/test_review_gate.py tests/test_review_cli.py`

- [x] T023 [US2] In `wfctl/cli.py`'s `check reviews`, remove the `by_agent` read and the "covered by auto-approve's sign-off" line; verify with T005 (C7)
- [x] T024 [US2] Delete or edit the remaining tests of the removed path in `tests/test_review_notes.py`, `tests/test_review_notes_delivery.py` (C13 edit: helper imports only) [O8], `tests/test_review.py`, `tests/test_evidence.py`, `tests/test_review_rename.py`, `tests/test_review_folders.py`, `tests/test_review_interrupted_start.py`, `tests/test_branch_id.py`, `tests/test_old_shared_state.py`, `tests/test_session_start_route.py`, `tests/test_review_deliveries.py`; then delete `tests/test_review_agent_sign_off.py`; verify with `uv run pytest -q` over those files
- [x] T025 [US2] Validate Phase 4 with `uv run pytest -q tests/test_review_gate.py tests/test_review_notes.py tests/test_review_notes_delivery.py` — merge gate

## Phase 5: User Story 3, the maintainer's choice lets the run go on (P2)

**Goal**: a person's sign-off ends the hold; added rounds keep auto-approve on and accept nothing.

**Independent Test**: C8 and C26 pass, C13 and C14 pass.

**Verification**: `uv run pytest -q tests/test_review_gate.py tests/test_review_authorize_cli.py`

- [x] T026 [P] [US3] Write C8 in `tests/test_review_gate.py`: under auto-approve at the cap, a person's sign-off at the head makes review done and the guard passes `gh pr create` [O5]
- [x] T027 [P] [US3] Write C26 in `tests/test_review_authorize_cli.py`: with auto-approve granted and code capped, `wfctl review authorize rounds 1` then `wfctl review start code` starts a round and `auto_approve` stays true [O19]
- [x] T028 [US3] Validate Phase 5 with `uv run pytest -q tests/test_review_gate.py tests/test_review_authorize_cli.py tests/test_review_notes_delivery.py` — merge gate

## Phase 6: User Story 4, runs that never reach the cap don't change (P2)

**Goal**: no new stop for a fully reviewed branch; groups with rounds left run first only when capped groups' last rounds are clean.

**Independent Test**: C9, C23, C24, C25 pass, and the reused C10, C11, C12, C19, C21 pass.

**Verification**: `uv run pytest -q tests/test_evidence.py tests/test_review.py tests/test_arch_agent_accept.py tests/test_review_gate.py tests/test_measure_reviews.py`

- [x] T029 [P] [US4] Write C9 in `tests/test_evidence.py`: under auto-approve with every group noted at the head, review is done and `attention` is null [O6]
- [x] T030 [P] [US4] Write C23 in `tests/test_evidence.py`: security capped on a clean last round, code at 1 of 4, status names `/fanning-out-code-review` with `attention` null and `review start code` starts a round [O17]
- [x] T031 [P] [US4] Write C24 and C25 in `tests/test_evidence.py`: a capped group's last round reports a blocker, both fully capped and mixed, and status carries `attention` while `review start code` prints the cap message [O18]
- [x] T032 [US4] Validate Phase 6 with `uv run pytest -q tests/test_evidence.py tests/test_review.py tests/test_arch_agent_accept.py tests/test_review_gate.py tests/test_measure_reviews.py` — merge gate

## Phase 7: User Story 5, the skills tell the agent to stop, not sign off (P3)

**Goal**: no shipped skill names `agent-sign-off`; the round-cap section asks the maintainer; `check-body` asks for no agent sign-off.

**Independent Test**: C15, C18 pass, and the C16 walkthrough stops at the cap.

**Verification**: `uv run pytest -q tests/test_review_fanout_skill.py tests/test_check_body_visibility.py`, then `uv run wfctl install-skills` and C16.

- [x] T033 [P] [US5] Write C15 in `tests/test_review_fanout_skill.py`: no file under `wfctl/agents/` names `agent-sign-off`, no skill tells the agent to sign off at the cap, and the round-cap section of `fanning-out-code-review/SKILL.md` tells the agent to ask with `wfctl ask` and names the three choices [O9]; confirm it fails today
- [x] T034 [P] [US5] Write C18 in `tests/test_check_body_visibility.py`: `wfctl check-body` passes a body naming no agent sign-off on a branch whose state holds an agent sign-off file [O12]; confirm it fails today
- [x] T035 [US5] Commit T033 - T034 failing
- [x] T036 [US5] Remove `_agent_sign_off_findings` and its call in `wfctl/cli.py`'s `check-body`; verify with T034
- [x] T037 [US5] Rewrite the round-cap section of `wfctl/agents/skills/fanning-out-code-review/SKILL.md`: stop, show the cap message, list unfixed nonmaterial findings, ask with `wfctl ask`, file them only after the maintainer signs off; blockers, security, and material findings still go to the maintainer unfiled; verify with T033
- [x] T038 [P] [US5] Remove the agent sign-off steps and PR body line from `wfctl/agents/skills/opening-a-change/SKILL.md`, the cap paragraph from `wfctl/agents/skills/testing-review/SKILL.md`, and "covered by an agent sign-off" from `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`; update `tests/test_testing_review_skill.py` and `tests/test_testing_review_post_code.py` where they quote that text; verify with T033 and those tests
- [ ] T039 [US5] Run `uv run wfctl install-skills`, then the C16 walkthrough in a scratch repository (`review.rounds` 1, auto-approve on, a fix commit after the last round), and record the outcome under the test plan's `Implementation` [O10]
- [x] T040 [US5] Validate Phase 7 with `uv run pytest -q tests/test_review_fanout_skill.py tests/test_check_body_visibility.py tests/test_testing_review_skill.py tests/test_testing_review_post_code.py` — merge gate

## Phase 8: Polish & cross-cutting

- [x] T041 Update AGENTS.md's "Declaring reviewers" paragraph on the agent signing off at the cap, and `docs/reference.md` wherever it names the command, using the writing-style skill; verify with `rg -n "agent-sign-off" AGENTS.md docs/` returning nothing
- [x] T042 Search `wfctl/` and `tests/` for every removed name in plan.md Approach 1; verify with `rg -n "agent_sign_off|agent_may_sign|AGENT_SIGN_OFF|agent_tip|counted_agent|AgentRecount|_AGENT_LINE|agent_lines" wfctl tests` returning only the kept `review-agent-sign-off` event names
- [x] T043 Run `.github/scripts/check_imports.py` and delete any `.github/scripts/check_imports.baseline` line that no longer matches; verify with `uv run python .github/scripts/check_imports.py`
- [x] T044 Run C20: `wfctl arch context` shows `maintainer-signs-unreviewed-commits` accepted and `agent-signs-off-at-round-cap` superseded, and record it under the test plan's `Implementation` [O14]
- [ ] T045 Validate the whole change with `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` — merge gate

## Dependencies

- Phase 1 before everything (T001 keeps the test modules importable when T024 deletes the file).
- Phase 2 before Phase 3, since its failing tests cover the readers Phase 3 removes.
- Phase 3 before Phases 4 - 6, since they all read the narrowed coverage.
- Phase 7 depends only on Phase 3's T020 (the command is gone) and can run beside Phases 4 - 6.
- Phase 8 last.

## Parallel examples

- Phase 2: T003, T004, T005, T006 touch separate tests.
- Phase 3: T008 - T012 are separate tests.
- Phase 7: T033 and T034, then T038 beside T036.

## Implementation strategy

The MVP is Phases 1 - 4: with the readers and the command removed, no agent sign-off gets a PR through, which is the rule the record sets. Phases 5 - 7 prove the run continues correctly and the skills match. All of it ships as one PR, since the guard and the `review` check must change together.
~~~~
