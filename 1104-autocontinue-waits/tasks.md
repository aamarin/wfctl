# Tasks: An unanswered question stops an unattended run

**Input**: the design documents in this folder
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/question-hold.md, test-plan.md

**Tests**: each behavior change starts with a failing test, committed before the
code (`testing-policy`). The `C` numbers name cases in `test-plan.md`.

**Format**: `[ID] [P?] [Story] [Obligations] Description`. `[P]` marks a task that
touches different files and waits on nothing incomplete.

## Phase 1: Setup

- [X] T001 [O1, O2, O3, O4, O7] Commit the failing tests that reproduce #1104 in tests/test_hook_auto_continue.py (C1 to C4)
- [X] T002 Rebase on `main` after PR #1216 merged; verified with `uv run pytest -q tests/test_hook_auto_continue.py`, where C1 to C3 fail and the rest pass

## Phase 2: Foundation, the events and the hold

**Purpose**: the prompt hook marks replies, and status reports an open question.
Nothing writes a `question` event yet, so a user sees no change.

- [X] T003 [P] [O5] Add the failing test for `reply` and `branch` on each kind of prompt in tests/test_hook_user_prompt.py (C8)
- [X] T004 [O9, O10, O11, O12, O13, O14, O17, O21, O25, O28] Add the failing tests for the hold in tests/test_status_attention.py: branches kept apart (C11), the line in `status` and `status --session` (C12), malformed events (C13, the event half), auto-approve turned off (C14, the status half), a block above it (C15), two questions (C18), the JSON shape (C22), no spec folder (C26), a review-cap approval above it (C29), and `wfctl log` with markup (C30)
- [X] T005 Commit T003 and T004 while they fail; verify with `uv run pytest -q tests/test_hook_user_prompt.py tests/test_status_attention.py`
- [X] T006 Write `reply` and `branch` on the `prompt` event in wfctl/cli.py, with `_is_reply` beside `_prompt_kind`; verify with C8
- [X] T007 Add `open_question` and `WAITING` to wfctl/evidence/_events.py and re-export both from wfctl/evidence/__init__.py; verify with C11, C13, and C18
- [X] T008 Add the fourth source to `_approval` in wfctl/_pipeline.py, reached with no spec folder too, and pass it `branch`; verify with C14, C15, C22, C26, and C29
- [X] T009 Print the waiting line above `next:` in wfctl/cli.py with `escape` and `soft_wrap=True`, and escape event fields in `log_cmd`; verify with C12 and C30

**Checkpoint**: a `question` event written by hand holds the run in status, and a reply clears it.

## Phase 3: User Story 1 - The run waits for an answer (Priority: P1)

**Goal**: a question stops the run, shows once, and closes on the user's reply.

**Independent Test**: under auto-approve, end a turn with a question and check
that wfctl doesn't send the agent on.

**Verification**:

- Automated: tests/test_hook_auto_continue.py and tests/test_status_attention.py
- Manual: the live check in T021
- Evidence: the hook prints the question once and logs no send

### Tests for User Story 1

- [X] T010 [US1] [O1, O8, O9, O23, O24] Add the failing tests for `asked_question` in tests/test_hook_auto_continue.py: messages that ask (C5), the 200-character limit and clean text (C10), several questions (C24), and URLs, unclosed fences, and stray backticks (C25)
- [X] T011 [US1] [O2, O6, O16, O26, O27] Add the failing tests for the hook: shown once (C6), a reply through the real prompt hook and then a send (C9, in tests/test_status_attention.py), a missing message while a question is open (C17), another hold that still prints each time (C27), and repeats, quotes, and rewording (C28)
- [X] T012 [US1] Commit T010 and T011 while they fail; verify with `uv run pytest -q tests/test_hook_auto_continue.py`

### Implementation for User Story 1

- [X] T013 [US1] Write `asked_question` in wfctl/session/_auto_continue.py as plan.md Design 1 describes; verify with C5, C7, C10, C24, and C25
- [X] T014 [US1] Record the question first in `_decide`, print its hold only when none was open before, and update the module docstring in wfctl/session/_auto_continue.py; verify with C1, C2, C6, C9, C17, C27, and C28
- [X] T015 [US1] Put the phrasing rule and the waiting instruction in wfctl/agents/skills/speckit-orchestrate/SKILL.md; verify with T020

**Checkpoint**: the question stops the run and is shown once.

## Phase 4: User Story 2 - A finished step still continues (Priority: P1)

**Goal**: a step that ends without a question is sent on, as it is today.

**Independent Test**: end a turn with a statement and check that wfctl names the next command.

**Verification**:

- Automated: C4, C7, C13, and C14 in tests/test_hook_auto_continue.py and tests/test_status_attention.py
- Manual: the same setup as T021
- Evidence: one `auto-continue` event for the stop

- [X] T016 [US2] [O4, O8, O12, O13] Add the tests for text that only looks like a question (C7), bad messages with no question open (C13, the message half), and auto-approve off logging nothing (C14, the hook half) in tests/test_hook_auto_continue.py. Write them with T010 so C7 is seen failing before T013

**Checkpoint**: #939 stays fixed.

## Phase 5: User Story 3 - The question outlives a restart (Priority: P2)

**Goal**: a new session sees the open question and keeps waiting.

**Independent Test**: log a question in one session, start another with
`/start-session`, and check that the question is still open.

**Verification**:

- Automated: C3, C19, and C23
- Manual: the restart and compaction checks in T020 and T021
- Evidence: `wfctl status --session` prints the question in the new session

- [X] T017 [US3] [O3, O18, O22] Add the failing tests for a subagent's report (C19, in tests/test_status_attention.py) and for questions asked in the user's turn, with subagents running, and past the restart threshold (C23, in tests/test_hook_auto_continue.py). Commit them with T012, before T014
- [X] T018 [P] [US3] Put the phrasing rule and the waiting instruction in step 8 of wfctl/agents/skills/start-session/SKILL.md; verify with T020 and `uv run pytest -q -k start_session`

**Checkpoint**: a restart doesn't lose the question.

## Phase 6: Documentation and checks

- [X] T019 [P] Say in AGENTS.md that an unanswered question is one of the holds that let a stop through, and add changes/1104.change.md with `uv run towncrier create`; verify with `uv run wfctl verify --light`
- [X] T020 [O19] Run `uv run wfctl install-skills` and exercise both skills as C20 describes; record what each session did
- [X] T021 [O15] Run the live check on an isolated state folder as C16 describes, without reinstalling the shared `wfctl`; record the result for the maintainer
- [X] T022 [O20] Run the finished rule over the recorded messages with an uncommitted script (C21), and record the count
- [X] T023 Read the coverage of the changed lines and add a test for any branch nothing exercises; verify with `uv run pytest -q --cov=wfctl --cov-branch` on the three test files
- [X] T024 Run `uv run wfctl doctor`, ruff, and mypy, and fix what they report. Check the diff adds no pipeline step, no model call, and no command that closes a question (FR-005, FR-015)

## Phase 7: Hold on a recorded question

- [X] T025 Add failing tests for `wfctl ask` (C40 to C46) in tests/test_status_attention.py and commit them
- [X] T026 Add `wfctl ask` in wfctl/cli.py, and `record_question` and `question_line` in wfctl/session/_auto_continue.py, shared with the Stop hook
- [X] T027 Tell the agent to run `wfctl ask` in both skills, and update AGENTS.md, docs/reference.md, the release note, and the `question-holds-unattended-run` record

## Dependencies & Execution Order

1. Phase 2 comes first, since the hook reads the hold from status.
2. T010, T011, T016, and T017 are written together and committed failing (T012) before T013 and T014.
3. T015, T018, and T019 wait for T014, so the text matches the code.
4. T020 to T022 need everything before them.

### Parallel Opportunities

T003 and T004 touch different files. So do T015, T018, and T019.

## Implementation Strategy

Everything ships in one PR. Phase 2 alone changes nothing a user sees, and the
hook without Phase 2 would log a question that status never reports. Story 2 is
the check that Story 1 doesn't go too far, so neither ships without the other.

The full `uv run wfctl verify` runs once, at the pipeline's full-verify pass, and
`wfctl measure` runs before the PR.
