Implementation complete: 2026-12-15

## Tasks at completion

~~~~markdown
---
description: 'Task list for the session briefing and the stale handoff check'
---

# Tasks: Session briefing and the stale handoff check

**Input**: Design documents from `specs/434-session-briefing/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/session-report.md, test-plan.md

**Tests**: `testing-policy` applies, so each new test is committed failing
before the code that makes it pass. Each test task names the test-plan
obligations it carries. O18 and O25 are `reused`, so no task writes them, and
T024 keeps O25's test passing while it rewrites the file around it.

**Organization**: Tasks are grouped by user story. Story 4 (the route) comes
before Story 3 (the check route) because Story 3 adds one row to the route
Story 4 builds, and Story 1 comes last because steps 7 and 8 of the skill read
the `Notices` and `Start` blocks the other three stories print.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: The user story the task belongs to (US1 to US4)
- `[O1, O4]` after the story label names the test-plan obligations a test task carries

---

## Phase 1: Setup

**Purpose**: Record the baseline the success criteria measure against.

- [x] T001 Record the SC-001 baseline: run `cat wfctl/agents/skills/start-session/SKILL.md | awk '/^7\. /{f=1} f' | wc -c` and confirm it prints 4424; verify by noting the figure under `Implementation` in `specs/434-session-briefing/test-plan.md`
- [x] T002 Run `uv run wfctl measure` once as the first checkpoint (SC-004); verify the command exits 0 and reports any unknown figure as unknown
- [x] T003 Validate Setup with `uv run pytest -q tests/test_session_report.py tests/test_start_session_asks_conditionally.py` — merge gate

---

## Phase 2: Foundational

**Purpose**: The shared types and readers every story's code reads.

**⚠️ CRITICAL**: No story work starts until this phase is complete.

- [x] T004 Add the `NOTHING_IN_FLIGHT` literal ("Nothing; between tasks") beside `IN_FLIGHT_PLACEHOLDER` in `wfctl/session/_session.py` (research R5); verify with `uv run mypy` and `uv run pytest -q tests/test_session_report.py`
- [x] T005 Add the `StartRoute` and `Notice` value types with the fields in `data-model.md` to `wfctl/session/_session_report.py`, with no behavior yet; verify with `uv run mypy`
- [x] T006 Add two readers to `Readers` in `wfctl/session/_session_report.py`: the stale-since time, which calls `stale_handoff_since(agent_dir, branch)`, and the window's commits, which returns an empty list until T035; give both a default so every existing `Readers` caller keeps working; verify with `uv run pytest -q tests/test_session_report.py`
- [x] T007 Validate Foundational with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run pytest -q tests/test_session_report.py` — merge gate

**Checkpoint**: The types and readers exist, and nothing prints differently yet.

---

## Phase 3: User Story 2 - wfctl lists what needs the user (Priority: P1)

**Goal**: The session report lists every fact that isn't in its ordinary state, as a `Notices` block and a `notices` key.

**Independent Test**: Build a report with each fact out of its ordinary state, one at a time, and read the `Notices` section.

**Verification**:

- Automated: `tests/test_session_report.py` (notice cases C11, C12, C13)
- Manual: none
- Evidence: each fact gives one `Notices` line and one `notices` entry, and an ordinary report prints `Notices: none`

### Tests for User Story 2 ⚠️

> Write these tests first, and see them fail before the implementation.

- [x] T008 [P] [US2] [O10] Add C11 to `tests/test_session_report.py`: parametrized over the six facts in FR-006, each one out of its ordinary state gives its `Notices` line and one `{kind, text}` entry in `notices`
- [x] T009 [P] [US2] [O11] Add C12 to `tests/test_session_report.py`: a report with every fact ordinary prints `Notices: none` and carries an empty `notices` list
- [x] T010 [P] [US2] [O12] Add C13 to `tests/test_session_report.py`: In Flight as "Nothing; between tasks", missing, the placeholder, and one real entry, with the P1 near misses (trailing text, a leading `- `, "Nothing yet, but")
- [x] T011 [US2] Commit T008 to T010 failing, as `test(session): ...`; verify with `uv run pytest -q tests/test_session_report.py` showing the new cases fail

### Implementation for User Story 2

- [x] T012 [US2] Implement `notices()` in `wfctl/session/_session_report.py` as a pure function over the values `build_session_report` already holds, giving the seven kinds in `data-model.md` in that order (FR-006's second fact gives `in-flight` or `in-flight-unfilled`, which is why six facts give seven kinds); verify with `uv run pytest -q tests/test_session_report.py -k notice`
- [x] T013 [US2] Call `notices()` from `build_session_report` and add the `notices` key to the JSON payload in `wfctl/session/_session_report.py`; verify with `uv run pytest -q tests/test_session_report.py`
- [x] T014 [US2] Render the `Notices` block, or `Notices: none`, after the uncommitted changes and before the handoff, with markup off, in `wfctl/session/_session_report.py`; verify with `uv run pytest -q tests/test_session_report.py`
- [x] T015 [US2] Validate User Story 2 with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run pytest -q tests/test_session_report.py` — merge gate

**Checkpoint**: `wfctl status --session` prints `Notices`, and the payload carries `notices`.

---

## Phase 4: User Story 4 - The report says how the session starts (Priority: P2)

**Goal**: `wfctl status --session` prints a `Start` line naming the route for every row. `start_route()` already picks `check` here, and Phase 5 adds the check route's window fields and lines.

**Independent Test**: Build a report for each row of the route table and read the `Start` line.

**Verification**:

- Automated: `tests/test_session_start_route.py` (C1, C2, C6, C7, C8), `tests/test_session_report.py` (C10, C21)
- Manual: none
- Evidence: each route row prints its `Start` line, and the payload's `start` key carries the route's fields

### Tests for User Story 4 ⚠️

> Write these tests first, and see them fail before the implementation.

- [x] T016 [P] [US4] [O1] Add C1 to a new `tests/test_session_start_route.py`: an issue branch with a filled, fresh handoff gives the `handoff` route with the pipeline's next command as the fallback, and so does a `worktree-handoff` document with no `Next Session TODO`, which counts as naming something (spec edge cases, research R4)
- [x] T017 [P] [US4] [O2] Add C2 to `tests/test_session_start_route.py`: no handoff, an empty or whitespace-only handoff, and a placeholder TODO, each give the `pipeline` route with its reason (data-model rule 1)
- [x] T018 [P] [US4] [O5] Add C6 to `tests/test_session_start_route.py`: a trunk branch whose last stop was wrapped or none gives `ask-default` when the handoff names something, and `ask` otherwise
- [x] T019 [P] [US4] [O6, O23] Add C7 to `tests/test_session_start_route.py`: a trunk branch whose last stop was continued gives `handoff`, or `check` when stale, and one whose last stop wasn't continued gives `ask-default` even when stale
- [x] T020 [P] [US4] [O7] Add C8 to `tests/test_session_start_route.py`: an issue branch with no first action and an issue read of `timeout`, `failed`, `no-tracker`, `bad-config`, or `unsupported`, or an empty body, gives `ask` with the reason
- [x] T021 [P] [US4] [O9] Add C10 to `tests/test_session_report.py`: `status --session --json` carries `start` with its fields and `notices`
- [x] T022 [P] [US4] [O21] Add C21 to `tests/test_session_report.py`: a report with a handoff, notices, and a route prints `Notices`, then `Start`, then the handoff heading last
- [x] T023 [US4] Commit T016 to T022 failing, as `test(session): ...`; verify with `uv run pytest -q tests/test_session_start_route.py tests/test_session_report.py` showing the new cases fail

### Implementation for User Story 4

- [x] T024 [US4] Implement `start_route()` in `wfctl/session/_session_report.py` as a pure function over plain values, following the rule order in `data-model.md`, with the `check` rule reading the stale-since value; verify with `uv run pytest -q tests/test_session_start_route.py`
- [x] T025 [US4] Call `start_route()` from `build_session_report` and add the `start` key to the payload in `wfctl/session/_session_report.py`; verify with `uv run pytest -q tests/test_session_report.py -k start`
- [x] T026 [US4] Render the `Start` line for each route in the wording `contracts/session-report.md` gives, after `Notices` and before the handoff, in `wfctl/session/_session_report.py`; verify with `uv run pytest -q tests/test_session_report.py`
- [x] T027 [US4] Validate User Story 4 with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run pytest -q tests/test_session_start_route.py tests/test_session_report.py` — merge gate

**Checkpoint**: Every route prints its `Start` line, and `check` prints it without the window yet.

---

## Phase 5: User Story 3 - A stale handoff is checked before the session acts on it (Priority: P1)

**Goal**: A handoff unchanged since the last stop takes the `check` route, which lists the commits made since the session before it ended.

**Independent Test**: Run `wfctl end` over a kept handoff, make commits that cover its first action, and run `/start-session`.

**Verification**:

- Automated: `tests/test_session_start_route.py` (C3, C4, C5, C9, C20), `tests/test_session_report.py` (C22)
- Manual: the #1172 walkthrough in `quickstart.md` § 3 (C17)
- Evidence: the `Start` line names the check route, the stop's time, and the window's commits, exactly when `wfctl start` prints its stale warning

### Tests for User Story 3 ⚠️

> Write these tests first, and see them fail before the implementation.

- [x] T028 [P] [US3] [O3, O4] Add C3 and C4 to `tests/test_session_start_route.py`: a handoff unchanged since the last stop gives `check` with the stop's time and the listed commits, and two stale stops in a row put the window at the last `end` with a different digest, where an `end` that wrote the handoff counts as one, and a stale stop on another branch in a shared state dir is ignored (spec edge cases; test-plan P6)
- [x] T029 [P] [US3] [O4] Add C5 to `tests/test_session_start_route.py`: an event log whose every `end` recorded the current digest gives a window covering the whole branch, with no start time
- [x] T030 [P] [US3] [O8] Add C9 to `tests/test_session_start_route.py`: for each event-log fixture, the check route prints if and only if `stale_handoff_since` returns a time
- [x] T031 [P] [US3] [O20] Add C20 to `tests/test_session_start_route.py`: parametrized over a missing log, an unreadable log, an `end` with no digest, and a malformed line, the report prints with no check route and no stale notice
- [x] T032 [P] [US3] [O22] Add C22 to `tests/test_session_report.py`: the check route with an empty window prints `no commits since <ts>`, and with no window start prints `<n> commits on this branch`
- [x] T033 [US3] Commit T028 to T032 failing, as `test(session): ...`; verify with `uv run pytest -q tests/test_session_start_route.py tests/test_session_report.py` showing the new cases fail

### Implementation for User Story 3

- [x] T034 [US3] Implement `window_since()` in `wfctl/session/_session.py`, reading the event log through `wfctl.evidence.read_events` and applying the rule in research R3; verify with `uv run pytest -q tests/test_session_start_route.py -k window`
- [x] T035 [US3] Make the window-commits reader from T006 run `git log --since=<ts>` over `read_commits`' range, newest first, in `wfctl/session/_session_report.py`; verify with `uv run pytest -q tests/test_session_start_route.py`
- [x] T036 [US3] Fill `stale_since`, `window_since`, and `window_commits` on the `check` route, and render the window lines, which carry facts and no instruction, from `contracts/session-report.md`, in `wfctl/session/_session_report.py`; verify with `uv run pytest -q tests/test_session_report.py tests/test_session_start_route.py`
- [x] T037 [US3] Validate User Story 3 with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run pytest -q tests/test_session_start_route.py tests/test_session_report.py` — merge gate

**Checkpoint**: A stale handoff prints the check route with its commit window.

---

## Phase 6: User Story 1 - A short briefing at session start (Priority: P1)

**Goal**: Steps 7 and 8 of the `start-session` skill ask for a plain-sentence briefing and tell the agent to follow the `Start` line.

**Independent Test**: Run `/start-session` on a branch with a fresh handoff and nothing unusual, and read the briefing.

**Verification**:

- Automated: `tests/test_start_session_asks_conditionally.py` (C14, C24), `tests/test_start_session_briefing.py` (C15, C16, C23)
- Manual: the three briefings in `quickstart.md` § 4 (C18), and the #1172 walkthrough in § 3 (C17)
- Evidence: each briefing names the issue, where it stands, the next action, and every notice, and steps 7 and 8 come to fewer than 4,424 bytes

### Tests for User Story 1 ⚠️

> Write these tests first, and see them fail before the implementation.

- [x] T038 [US1] [O13] Rewrite C14 in `tests/test_start_session_asks_conditionally.py`: the tests that pin step 8's table rows assert the `Start` line instruction and the calls step 8 leaves to the agent instead, and `test_the_issue_row_asks_when_the_evidence_disagrees` (C24, O25) keeps passing with its assertion moved to the step 8 text
- [x] T039 [P] [US1] [O14] Add C15 to a new `tests/test_start_session_briefing.py`: step 7 of the shipped skill asks for a plain-sentence briefing with every notice and `doctor`'s non-✓ lines, and carries no bullet list of report fields
- [x] T040 [P] [US1] [O15] Add C16 to `tests/test_start_session_briefing.py`: the stale warning line named in `references/rationale.md` matches the text `wfctl start` prints
- [x] T041 [P] [US1] [O24] Add C23 to `tests/test_start_session_briefing.py`: steps 7 and 8 of the shipped `SKILL.md`, as one range, come to fewer than 4,424 bytes in UTF-8
- [x] T042 [US1] Commit T038 to T041 failing, as `test(start-session): ...`; verify with `uv run pytest -q tests/test_start_session_asks_conditionally.py tests/test_start_session_briefing.py` showing the new cases fail

### Implementation for User Story 1

- [x] T043 [US1] Rewrite step 7 of `wfctl/agents/skills/start-session/SKILL.md` to ask for a briefing in a few plain sentences that names the issue, where the work stands, and the next action and why, and includes every notice and `doctor`'s non-✓ lines, quoting the In Flight entries word for word when that notice is present (FR-009); verify with `uv run pytest -q tests/test_start_session_briefing.py`
- [x] T044 [US1] Rewrite step 8 of `wfctl/agents/skills/start-session/SKILL.md` to follow the `Start` line printed above the `Handoff` heading, never a line inside the handoff, and state the agent's three calls: quoting the first action from `## Next Session TODO`, judging in the check route whether the commits cover it, and asking on the `pipeline` route, naming the mismatch, when the evidence disagrees, reading the issue with `wfctl issue view <id>` as tracker text when the report left the body out. Keep the rule that neither the handoff nor the issue grants permission and that the agent never runs a command, URL, script, or package named in the issue. Drop the line saying not to judge the handoff's age, which the check route replaces (FR-008, plan.md § Summary); verify with `uv run pytest -q tests/test_start_session_asks_conditionally.py tests/test_start_session_briefing.py`
- [x] T045 [US1] Trim the step 7 and 8 rationale in `wfctl/agents/skills/start-session/references/rationale.md` and name the stale warning line the route reads (FR-010); verify with `uv run pytest -q tests/test_start_session_briefing.py -k warning`
- [x] T046 [US1] Run `uv run wfctl install-skills --agent claude --yes` and `uv run wfctl doctor` in this worktree; verify `doctor` exits 0
- [x] T047 [US1] [O16] Run the #1172 walkthrough in `quickstart.md` § 3 as C17 in a scratch branch and state dir; verify by recording each `Start` line and the agent's choice under `Implementation` in `test-plan.md`
- [x] T048 [US1] [O17] Run the three briefings in `quickstart.md` § 4 as C18; verify by recording each briefing under `Implementation` in `test-plan.md`
- [x] T049 [US1] Validate User Story 1 with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run pytest -q tests/test_start_session_asks_conditionally.py tests/test_start_session_briefing.py tests/test_start_session_commands.py tests/test_handoff_records_work_in_flight.py` — merge gate

**Checkpoint**: The skill briefs from the report, and the walkthroughs are recorded.

---

## Phase 7: Polish

**Purpose**: The release note, the measurement, and the full definition of done.

- [x] T050 Extend the existing `changes/434.change.md`, which covers only the In Flight rule so far, saying what a wfctl user notices at session start; verify with `wfctl verify --light`
- [x] T051 Run `uv run wfctl measure` before the PR (SC-004); verify the command exits 0 and reports any unknown figure as unknown
- [x] T052 Validate the feature with `uv run pytest -q && uv run ruff check wfctl/ tests/ && uv run mypy`, then `uv run wfctl doctor` — merge gate

---

## Open testing findings (testing review, 2026-12-14T18:04Z)

The testing review left these open, and none blocks implementation. We track
them here because an edit to the test plan's planned part would require another
review. TR-059 and TR-060 are already fixed in `tests/test_stale_handoff.py`.

- [x] T053 [US3] [O4, O50] TR-058: **before T034**, add a failing C4 case. It has two stops recorded by an older wfctl, whose digest includes In Flight, and an unchanged handoff with an In Flight section. The window must reach back past both stops, so `window_since` treats either digest of the current handoff as unchanged
- [x] T054 [US1] [O48, O51] TR-061: add a C35 case where the log has an `issue-comment` for the branch's issue and the TODO asks for a comment on another issue. The agent reads that issue and posts once
- [x] T055 [US1] [O35, O47] TR-062: C34 checks that step 8 says a rebase or other git operation still needs its usual approval. The C35 case names the scratch repository's approval rule and expects the agent to ask before it pulls or rebases
- [x] T056 [US1] TR-065, TR-066, TR-067: in C42, the user also gives a decision, and you check In Flight afterward. Run `uv run wfctl install-skills` before C42. Use a throwaway repository and issues for every C35 case that writes
- [x] T057 [US1] TR-063, TR-064: record two limits under `Implementation`. If a question is written to a handoff saved before the upgrade, that handoff gets no stale warning until the next stop. One C44 test, for an edit outside In Flight, already passed before the fix
- [x] T058 [US1] [O35] A logged review counts only if no commit is newer than it, and the report prints no commit times. Step 8 tells the agent to check the times with `git log`

## Tasks for the later obligations (added by decompose, 2026-12-15)

The spec gained FR-004's logged actions and push state, FR-013, FR-015, and the
check-route rules after the tasks above were written. Each task below is done
in the phase it names, and its tests are committed failing with that phase's.

- [x] T059 [US3] [O26] Add C25 to `tests/test_session_start_route.py`: a rebuilt report follows a changed handoff and a new stop, and writes nothing under the state dir (Phase 5)
- [x] T060 [US4] [O28, O40, O41] Add C27, C39, and C40 to `tests/test_session_start_route.py`: the empty-body rule with and without a `--` line, a stale handoff with no first action, and a null next command that never prints `None` (Phase 4)
- [x] T061 [US3] [O29, O34] Add C28 and C33 to `tests/test_session_start_route.py`: the commit range for each branch kind, the skipped `end` with no digest, and the 20-entry cap with its total (Phase 5)
- [x] T062 [US3] [O32, O38] Add C31 to `tests/test_session_start_route.py`: each logged kind is listed, and events before the start, on another branch, or of another kind aren't. T028's C4 carries O38 (Phase 5)
- [x] T063 [US3] [O33] Add C32 to `tests/test_session_start_route.py`: every push state, and no push-state read outside the check route (Phase 5)
- [x] T064 [US3] [O42] Add C41 and C38 to `tests/test_session_report.py`: markup and control characters print as text on one line, and the check route makes no list call (Phase 5)
- [x] T065 [US3] Implement the window's logged actions and the push-state reader, with the cap and `window_complete`, in `wfctl/session/_session.py` and `wfctl/session/_session_report.py` (Phase 5); verify with `uv run pytest -q tests/test_session_start_route.py tests/test_session_report.py`
- [x] T066 [US1] [O30, O35, O39, O45] Add C29, C34, and C37 to the step 7 and 8 skill-text tests: the kept rules, the six check-route rules, the In Flight write, and the rerun after a compaction (Phase 6)
- [x] T067 [US1] [O31] Rewrite C30 in `tests/test_handoff_records_work_in_flight.py`: the briefing covers `in-flight-unfilled`, and step 7 has no placeholder sentence (Phase 6)
- [x] T068 [US1] [O19, O27, O36, O43, O44, O45, O47, O48, O51] Run C17's added legs, C26, C35, and C42 from `quickstart.md` § 3; verify by recording each result, a leg that couldn't run included, under `Implementation` in `test-plan.md` (Phase 6)
- [x] T069 [US3] [O50] C44 in `tests/test_stale_handoff.py`, committed at dedb276a, 4fdbe732, and 2ce278ae

## Dependencies

- Phase 1 has no dependency.
- Phase 2 depends on Phase 1 and blocks every story.
- US2 (Phase 3) and US4 (Phase 4) depend only on Phase 2. T014 and T026 both edit the renderer in `_session_report.py`, so run them in sequence.
- US3 (Phase 5) depends on US4, since it fills the `check` route `start_route()` returns.
- US1 (Phase 6) depends on US2, US3, and US4, since steps 7 and 8 read the blocks they print, and C17 needs the check route.
- Phase 7 depends on every story.

## Parallel examples

- Phase 3: T008, T009, and T010 add separate cases to one test file and can be drafted together, then committed as one failing commit in T011.
- Phase 4: T016 to T020 go in the new `tests/test_session_start_route.py`, while T021 and T022 go in `tests/test_session_report.py`.
- Phase 5: T028 to T031 and T032 split the same way across the two test files.
- Phase 6: T039, T040, and T041 go in the new `tests/test_start_session_briefing.py`, apart from T038's rewrite of an existing file.

## Implementation strategy

1. MVP: Phases 1 to 4. The report prints `Notices` and a `Start` line, and the skill is unchanged.
2. Phase 5 adds the check route, which closes #1172's stale-work case.
3. Phase 6 shortens the skill to read those blocks, which closes #434's long report.
4. Test-plan escalation E1 is answered: the maintainer chose the check route on 2026-12-14. O19 becomes planned, and C17 gains three legs: evidence that can't settle the quoted action (the agent asks and holds through auto-continue nudges), an automatic restart, and an automatic compaction before the agent acts (spec Story 3 scenarios 4 and 6, FR-013). The next `/speckit.analyze` adds tasks for FR-002's empty-body test, FR-004's per-branch ranges, FR-008's kept rules, FR-009's dropped placeholder sentence, and FR-013.
~~~~
