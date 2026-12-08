Implementation complete: 2026-12-08

## Tasks at completion

~~~~markdown
---
description: 'Tasks for #1009: a Stop hook keeps an autonomous run moving'
---

# Tasks: A Stop hook keeps an autonomous run moving

**Input**: `spec.md`, `plan.md`, `data-model.md`, `research.md`, `quickstart.md`, `contracts/`, and `test-plan.md` in this folder, and the design records `design.md` lists.
**Prerequisites**: plan.md and spec.md are reviewed (`scans/plan-review.md`, review 2026-12-08T19:40Z, satisfied).

**Tests**: every case in `test-plan.md` marked `Fails before: yes` is written and seen failing before its code, and the failing test is committed first (`testing-policy.md`). Each test task names the obligations it carries.

**Organization**: one phase per user story in `spec.md`, after a foundational phase holding the status payload and record-check changes that several stories read.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story the task belongs to (US1 - US5)

## Phase 1: Setup

**Purpose**: settle the two assumptions the plan checks before implement (research R2 and R3).

- [x] T001 Record what Claude Code passes to `UserPromptSubmit` and `Stop` in one live session: whether `prompt` and `background_tasks` are present, and whether `background_tasks` lists a shell command the agent started in the background, such as a Codex reviewer. Write the answers under `## Implementation` in `test-plan.md`; verify by reading the logged inputs. This needs a temporary logging hook in `.claude/settings.local.json`, which the user adds and removes.
- [x] T002 [P] Time `wfctl status --json` on this branch and record it under `## Implementation` in `test-plan.md` (C30's status half); verify the time is under 1 second.

---

## Phase 2: Foundational

**Purpose**: the record check shared with `agent-accept`, the `approval` field on a reading, and the payload's `progress` field and version. US1, US2, and US4 read these.

**Verification**: `uv run pytest -q tests/test_arch_agent_accept.py tests/test_status_contract.py`, with the existing `agent-accept` tests passing untouched.

- [x] T003 [P] Write C28 in `tests/test_arch_agent_accept.py` [O22]: for a threat model, a testing policy, a supersede, and a person's earlier accept, `agent_accept_blocker` returns a reason and `agent-accept` refuses with its existing message, and a record passing all four gets None. Commit it failing.
- [x] T004 Add `agent_accept_blocker(record, records) -> str | None` to `wfctl/arch/` and export it from `wfctl/arch/__init__.py`. Move the checks in `_refuse_threat_model`, `_refuse_testing_policy`, `_refuse_successor`, and `_refuse_person_accepted` in `wfctl/cli.py` onto it, keeping each message; verify with C28 and the existing `tests/test_arch_agent_accept.py`.
- [x] T005 [P] Write C15 in `tests/test_status_contract.py` [O14]: the payload version is `1.5` in `STATUS_PAYLOAD_VERSION` and `wfctl/contracts/status-payload.json`, the shape test passes with `steps[].progress` as the one new path, implement reports `progress: 3` with 3 of 5 tasks done, review reports `progress: 2` with 2 `review-complete` events in the branch's event log, plan reports `progress: 2` with 2 `## Review` sections in `scans/plan-review.md`, and every other step reports null. Commit it failing.
- [x] T006 Add `progress: int | None` to each step in the payload built in `wfctl/_pipeline.py`: `implement` from `Evidence.tasks_done`, `review` from the count of `review-complete` events in the branch's event log (an event with no `branch` key matches every branch, as `_plan_review._events` reads them), and `plan` from the count of `## Review` sections in `scans/plan-review.md`. Bump `STATUS_PAYLOAD_VERSION` and `wfctl/contracts/status-payload.json` to `1.5` and add the `steps[].progress` path as `number | null`; verify with C15.
- [x] T007 Add `approval: str | None = None` to `Assessment` in `wfctl/_evidence.py`, and carry it onto the step in `build_report`; verify with `uv run pytest -q tests/test_status_contract.py` and the existing status tests, which must pass unchanged.
- [x] T008 Validate Phase 2 with `uv run pytest -q tests/test_arch_agent_accept.py tests/test_status_contract.py && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

---

## Phase 3: User Story 1 - An unattended run keeps going between steps (Priority: P1) 🎯 MVP

**Goal**: with auto-approve on and nothing on the stop list, the agent's stop is blocked and it's told the next command.

**Independent Test**: with auto-approve on, a `pipeline` prompt event for the session, and a branch whose next step is automatic, run the hook on a Stop input. It prints the block with `next_command` and writes one `auto-continue` event.

**Verification**: `uv run pytest -q tests/test_hook_auto_continue.py tests/test_install_hook_merge.py`, then quickstart steps 1 and 2.

### Tests for User Story 1

- [x] T009 [P] [US1] Write C1, C2, C9, and C10 in `tests/test_hook_auto_continue.py` [O1, O2, O8, O10, O9]: auto-approve off never runs status, `next_command: null` lets the stop through, no case holding prints the block with `next_command` and writes one `auto-continue` event with the session and digest, and a status that exits non-zero or prints non-JSON lets the stop through with exit 0. Commit them failing.
- [x] T010 [P] [US1] Write C11 and C32 in `tests/test_hook_auto_continue.py` [O9]: empty, non-JSON, a wrong-typed `background_tasks`, a missing `session_id`, and a missing `cwd` each exit 0, a missing `transcript_path` or `background_tasks` goes on to the next check, and with auto-approve on each failure case named in the contract prints its `systemMessage`, while auto-approve off or no usable `cwd` prints nothing. Commit them failing.
- [x] T011 [P] [US1] Write C5 and C6 in `tests/test_hook_auto_continue.py` [O5, O6]: a context above `WFCTL_RESTART_THRESHOLD` lets the stop through, a non-empty `background_tasks` lets it through, an empty list and a missing key don't, and an entry in the shape T001 recorded for a background shell command lets it through. Commit them failing.
- [x] T012 [P] [US1] Write C17, C18, and C24 in `tests/test_install_hook_merge.py` [O16, O9]: `install-skills --agent claude` adds `auto-continue` as its own Stop entry beside `session-restart`, a second install leaves one of each, the base, `codex`, and `bob` layers get none, `doctor` reports a Claude tree missing the entry, and the installed command run with a Stop input on stdin exits 0. Commit them failing.

### Implementation for User Story 1

- [x] T013 [US1] Create `wfctl/session/_auto_continue.py` with the decision in `contracts/hook-auto-continue.md` steps 1 - 5, 7, 8, and 11, leaving step 6 to T030, step 9 to T024, and step 10 to T034, running `[sys.argv[0], "status", "--json"]` from the repository root with a 10-second timeout (research R1), reusing `threshold()` and `occupancy()` from `wfctl/session/_restart.py`, and falling back to `outstanding_children(transcript)` when `background_tasks` is missing. Export its entry point lazily from `wfctl/session/__init__.py`; verify with T009 - T011.
- [x] T014 [US1] Dispatch `hook auto-continue` in `wfctl/_entry.py` without loading `wfctl.cli`, beside `_RESTART_ARGV`, and add the typer fallback command in `wfctl/cli.py`; verify with C24 in T012.
- [x] T015 [US1] Add the `Stop` entry `wfctl hook auto-continue 2>/dev/null || true` to `MANAGED_HOOKS` and its `_HOOK_GONE` text in `wfctl/cli.py`, kept out of the `bob` targets (research R6); verify with C17 and C18 in T012 and `uv run wfctl doctor`.
- [x] T016 [US1] Validate US1 with `uv run pytest -q tests/test_hook_auto_continue.py tests/test_install_hook_merge.py && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

---

## Phase 4: User Story 2 - The run stops where a person is needed, and says why (Priority: P1)

**Goal**: status reports `approval` for the three holds only a person clears, and the hook lets the stop through naming it.

**Independent Test**: put a review group past its round cap with the agent's sign-off refused. `wfctl status --json` reports `attention.kind == "approval"` with the sign-off command, and the hook lets the stop through naming it.

**Verification**: `uv run pytest -q tests/test_status_attention.py tests/test_hook_auto_continue.py`.

### Tests for User Story 2

- [x] T017 [P] [US2] Write C12, C13, and C14 in `tests/test_status_attention.py` [O11, O12, O13]: a capped review with `agent-sign-off` refused, and a cap of 0, each report `approval` with the sign-off command, the rank is `blocked`, `approval`, `manual`, `stalled` with the outranked condition still readable, and brainstorm held on a missing record reports no `approval`. Commit them failing.
- [x] T018 [P] [US2] Write C25 and C26 in `tests/test_status_attention.py` [O20]: under auto-approve, a branch-added record with a threat model, a testing policy, a supersede, a record the branch edits, and any record with no grant each report `approval` naming `wfctl arch accept <slug>`, a record the agent can accept reports none, and a branch-edited proposed record reports `approval` at `implement`, `review`, and `pre-open` in turn. Commit them failing.
- [x] T019 [P] [US2] Write C27 in `tests/test_status_attention.py` [O21]: under auto-approve, an `Outstanding` row in the clarify scan's newest session reports a person needed at `clarify` naming `/speckit.clarify` and the scan file, and only `Resolved` and `Deferred` rows, or an `Outstanding` row in an older session, report none. Commit it failing.
- [x] T020 [P] [US2] Write C3 in `tests/test_hook_auto_continue.py` [O3]: each `attention` kind, `blocked`, `approval`, `manual`, and `stalled`, lets the stop through and names the kind. Commit it failing.

### Implementation for User Story 2

- [x] T021 [US2] Set `Assessment.approval` in the `review` reader in `wfctl/_evidence.py` on every capped reading that carries a reason, to the command its remedy names, and add the `approval` kind and rank to `_derive_attention` in `wfctl/_pipeline.py`; verify with C12 - C14.
- [x] T022 [US2] Add the record source to `build_report` under auto-approve when the current step sets no `approval`: every proposed record from `branch_records(...)`, counted as refused when the added-only listing leaves it out, when `newest_is_grant` finds no grant, or when `agent_accept_blocker` returns a reason, giving `wfctl arch accept <slug>` for the first by slug; verify with C25 and C26.
- [x] T023 [US2] Add `scan_outstanding(spec_dir, step) -> list[str]` to `wfctl/_evidence.py` (research R5) and the clarify source in `build_report` under auto-approve; verify with C27.
- [x] T024 [US2] Let the hook through on a non-null `attention` with the contract's step 9 message in `wfctl/session/_auto_continue.py`; verify with C3.
- [x] T025 [US2] Validate US2 with `uv run pytest -q tests/test_status_attention.py tests/test_hook_auto_continue.py && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

---

## Phase 5: User Story 3 - The user can talk to the agent mid-run (Priority: P2)

**Goal**: a turn the user starts with an ordinary message ends when the agent answers. A turn started with a pipeline command keeps moving.

**Independent Test**: feed the prompt hook a question, then run the Stop hook, which lets the stop through. Feed it `/speckit.plan`, and the Stop hook blocks.

**Verification**: `uv run pytest -q tests/test_hook_user_prompt.py tests/test_hook_auto_continue.py`.

### Tests for User Story 3

- [x] T026 [P] [US3] Write C16 in `tests/test_hook_user_prompt.py` [O15]: `/speckit.plan`, `/speckit.plan some args`, leading whitespace, a pass command, `/start-session`, `/speckit.orchestrate`, `/speckit-plan`, `/speckit-orchestrate`, and `/fanning-out-code-review` write `pipeline`, and a question, `continue`, `Continue.`, `/speckit.planx`, and a sentence naming `/speckit.plan` mid-way write `user`. Commit it failing.
- [x] T027 [P] [US3] Write C4 and C23 in `tests/test_hook_auto_continue.py` [O4, O7]: a newest `prompt` event of `user`, none, and `pipeline` then `user` each let the stop through, and session A's `pipeline` event and sends don't count for session B. Commit them failing.

### Implementation for User Story 3

- [x] T028 [US3] Add `pipeline_commands(repo_root) -> frozenset[str]` to `wfctl/_pipeline.py` (research R7); verify with C16.
- [x] T029 [US3] Read stdin in `_hook_user_prompt` in `wfctl/cli.py` and append the `prompt` event per `contracts/hook-user-prompt.md`, writing nothing on a terminal, empty, or non-JSON stdin and leaving the digest output unchanged; verify with C16 and the existing `tests/test_hook_user_prompt.py`.
- [x] T030 [US3] Add the turn-owner check, contract step 6, to `wfctl/session/_auto_continue.py`; verify with C4 and C23.
- [x] T031 [US3] Validate US3 with `uv run pytest -q tests/test_hook_user_prompt.py tests/test_hook_auto_continue.py && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

---

## Phase 6: User Story 4 - A stuck agent isn't sent back forever (Priority: P2)

**Goal**: 3 sends with the same digest let the next stop through with "didn't move", and real progress restarts the count.

**Independent Test**: record 3 sends of one digest for a session, and the 4th stop goes through with the message. Record a `review-complete` event between sends, and the stops keep blocking.

**Verification**: `uv run pytest -q tests/test_hook_auto_continue.py`.

### Tests for User Story 4

- [x] T032 [P] [US4] Write C7, C8, and C29 in `tests/test_hook_auto_continue.py` [O7]: 2 sends of one digest block the next and record a 3rd, 3 sends let it through with the message, a changed digest mid-run restarts the count, a fresh process given session A's 3 sends lets the stop through, and session B with the same digest blocks. Commit them failing.
- [x] T033 [P] [US4] Write C31 and C33 in `tests/test_hook_auto_continue.py` [O7], against payloads `build_report` produces: a failed light run at two commits gives one digest, a changed sub-step state or implement `progress` from 12 to 13 gives a new one, a `review-complete` event between stops gives a new one, after the last finished run 3 more unchanged stops block and the next goes through, and a new `## Review` section in `scans/plan-review.md` gives a new digest. Commit them failing.

### Implementation for User Story 4

- [x] T034 [US4] Add the digest from the data model, over `current`, `next_command`, each step's `name`, `state`, and `progress`, and each sub-step's `name` and `state`, and the cap at contract step 10, to `wfctl/session/_auto_continue.py`, counting only the session's sends after its newest `prompt` event; verify with C7, C8, C29, C31, and C33.
- [x] T035 [US4] Validate US4 with `uv run pytest -q tests/test_hook_auto_continue.py && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

---

## Phase 7: User Story 5 - Finished steps start the next one by themselves (Priority: P3)

**Goal**: under auto-approve the orchestrate skill starts an automatic next command in the same turn, and stops on `attention`.

**Independent Test**: on a tree installed with `uv run wfctl install-skills --agent claude`, the installed skill says to start the next command in the same turn and stops on a non-null `attention`.

**Verification**: `uv run pytest -q tests/test_orchestrate_skill.py`, then C20 on an installed tree.

### Tests for User Story 5

- [x] T036 [P] [US5] Write C19 in `tests/test_orchestrate_skill.py` [O17]: the installed skill says to start the next command in the same turn, no longer says to print it and stop under auto-approve, and has an `attention` branch after the stall branch. Commit it failing.

### Implementation for User Story 5

- [x] T037 [US5] Edit `wfctl/agents/skills/speckit-orchestrate/SKILL.md` per `contracts/orchestrate-skill.md`; verify with C19 and `uv run wfctl install-skills --agent claude`.
- [x] T038 [US5] If T001 found that `background_tasks` doesn't list a background shell command, edit `wfctl/agents/skills/fanning-out-code-review/SKILL.md` to start each command reviewer inside a subagent, and record the change under `## Implementation` in `test-plan.md`; verify on an installed tree by running one review group and checking the Stop input during the run. If T001 found it does, record that no edit was needed.
- [x] T039 [US5] Run C20 [O17, O8, O23]: `uv tool install --force .`, check status reports the `approval` stop on this branch, then with the branch's records accepted by the user, or on a scratch branch with none, follow quickstart steps 3 - 6 and record the result under `## Implementation` in `test-plan.md`. Put the released wfctl back (quickstart step 8).
- [x] T040 [US5] Validate US5 with `uv run pytest -q tests/test_orchestrate_skill.py && uv run wfctl doctor` — merge gate

---

## Phase 8: Polish & Cross-Cutting Concerns

- [x] T041 [P] Name the auto-continue hook beside the restart hook in `AGENTS.md`'s Session state section, including that it lets a stop through when auto-approve is off; verify by reading the section against `contracts/hook-auto-continue.md`.
- [x] T042 [P] Check `changes/1009.addition.md` describes the shipped behavior, and update it if implement changed any of it; verify with `uv run towncrier build --draft`.
- [x] T043 Time `wfctl hook auto-continue` with auto-approve off on a Stop input, and `wfctl status --json` at the review and full-verify steps (C30) [O24], and record both under `## Implementation` in `test-plan.md`.
- [x] T044 Validate the feature with `wfctl verify --light` — merge gate

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1): T001 needs the user to add and remove a logging hook. T002 has no dependency.
- Foundational (Phase 2): blocks US1, US2, and US4, since they read `progress`, `approval`, and `agent_accept_blocker`.
- US1 (Phase 3): needs Phase 2 and T001's answer for C6.
- US2 (Phase 4): needs Phase 2. T024 needs T013.
- US3 (Phase 5): needs T013 for T030. T028 and T029 need nothing from US1.
- US4 (Phase 6): needs T013 and T006.
- US5 (Phase 7): T037 needs nothing. T038 needs T001. T039 needs US1 - US4 and the user's accept of the branch's records or a scratch branch.
- Polish (Phase 8): after the stories it describes.

### Within Each User Story

- Tests are written and committed failing before the code.
- The validation task closes each phase.

### Parallel Opportunities

- T003 and T005 in Phase 2 touch different files.
- The test tasks within each story are marked [P].
- T026 - T029 in US3 can run beside US2.
- T036 and T037 in US5 can run as soon as Phase 2 is done.

## Parallel Example: User Story 1

```text
T009 tests/test_hook_auto_continue.py  (C1, C2, C9, C10)
T012 tests/test_install_hook_merge.py  (C17, C18, C24)
```

T010 and T011 add to the same file as T009, so they run after it in one session.

## Implementation Strategy

### MVP First

Phase 2 and US1 give a hook that sends an agent back between steps. With US2 it stops where a person is needed. Ship neither without US2, since US1 alone would send the agent back at a sign-off it can't give, until the 3-send cap lets it go.

### Incremental Delivery

1. Phase 2: the payload and record-check changes, with no behavior a user sees beyond the payload version.
2. US1 and US2 together: the hook and the `approval` stop.
3. US3 and US4: turn ownership and the cap.
4. US5: the skill change and the walkthrough.
~~~~
