# Tasks: Keep the live agent scenarios as regression tests

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, and `test-plan.md` in this folder
**Prerequisites**: The maintainer signed off on the plan on 2026-12-24

**Tests**: A failing test is committed before the code that makes it pass (`testing-policy`). Each test task names its cases (`C`) and obligations (`O`) from `test-plan.md`, and the case there gives the full expected behavior. When a case covers more than one task, the task says which part it carries.

**Sessions**: Nothing before Phase 8 starts an agent session. Every automated test uses a stub `claude`.

## Format: `[ID] [P?] [Story] [Obligations] Description`

- **[P]**: Can run beside the tasks next to it, since it changes other files and depends on none of them
- **[Story]**: The user story in `spec.md`
- **[O…]**: The obligations a test task carries

---

## Phase 1: Setup

**Purpose**: The new folder exists, the checks cover it, and it isn't shipped.

- [X] T001 [O49] Write failing tests for C56 in `tests/test_changed_tests.py` (a changed scenario and a changed example each select the scenario tests), and for C42 in `tests/test_live_scenarios_cli.py` (the built wheel has no `live_scenarios` file, and the same check fails on a made-up file list that has one)
- [X] T002 Create `live_scenarios/__init__.py`, `live_scenarios/__main__.py`, and `live_scenarios/_cli.py` with the argument parser from `contracts/command.md`. Add `live_scenarios` to `[tool.mypy] files` in `pyproject.toml`, add `live_scenarios/` to both `ruff` commands in `wfctl.json`, and map `live_scenarios/` and `tests/live_scenarios_examples/` to `tests/test_live_scenarios_*.py` in `.github/scripts/changed_tests.py`; verify with `uv run pytest -q tests/test_changed_tests.py tests/test_live_scenarios_cli.py`
- [X] T003 Validate Phase 1 with `uv run mypy`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run wfctl check config`, and the tests in T001 — merge gate

---

## Phase 2: Foundational

**Purpose**: The starting repositories, the saved attempt, and the attempted actions. Every story needs all three. The repositories come first, since nobody has built the old ones with the current wfctl (`research.md` R15).

### The model

- [X] T004 [O53, O63] Write failing tests in `tests/test_live_scenarios_checks.py` for the parts of C35 and C7 that need no scenario: a repeated scenario number, variant name, or check name is an error, and so is a finding the check doesn't list. Add C46's rule that a scenario with `objective-used` is an error when it names no place for the objective or says `left out on purpose`
- [X] T005 Write `Scenario`, `Variant`, `Session`, `Check`, and `Finding` in `live_scenarios/_model.py` with the fields and rules in `data-model.md`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`

### The starting repositories

- [X] T006 [O20, O48] Write failing tests for C17 in `tests/test_live_scenarios_fixtures.py`: the environment `research.md` R6 gives, no GitHub token, separate folders, remotes, and trackers for two attempts, and a tracker that creates, comments on, edits, and reads back an issue through the tested wfctl
- [X] T007 Write `live_scenarios/fixtures/_repository.py`: the Git repository and its local remote, the environment in R6, the stand-in `gh`, the `wfctl` wrapper that logs each call, `install-skills`, and the file-backed tracker from #1190's `local-tracker.sh` with `comment` and `edit` added (R7); verify with `uv run pytest -q tests/test_live_scenarios_fixtures.py`
- [X] T008 [O6, O12, O13, O14, O15] Write failing tests in `tests/test_live_scenarios_fixtures.py` for C46 on scenarios 1 to 9: each one builds with the current wfctl and has the starting condition FR-029 gives it, and scenario 7's `wfctl.json` sets one reviewer for each of the two review groups. Build each repository once for each test session and copy it
- [X] T009 Move #1190's `build.py` (in `1190-plan-review-gaps/evidence/live-scenarios/` on `specs-trunk`) to `live_scenarios/fixtures/_ledger.py`, and write `live_scenarios/scenarios/__init__.py` and `s01.py` to `s04.py` in `live_scenarios/scenarios/` with their build, expected state, sessions, caps (R4), and allowed tools (R16). If the old builder doesn't work with the current wfctl, fix the builder and never change wfctl; verify with `uv run pytest -q tests/test_live_scenarios_fixtures.py`
- [X] T010 Write `s05.py` to `s09.py` in `live_scenarios/scenarios/` on the same builder. Scenario 5 has a rule fixed twice with its first finding open, scenario 6 is missing a saved round, scenario 7 has four sessions with the prepared implementation committed before the last one, scenario 8 has four sessions with the maintainer's answer, and scenario 9 has two open findings about `plan.md` that break the same rule (R19); verify with `uv run pytest -q tests/test_live_scenarios_fixtures.py`
- [X] T011 [O1, O6, O34, O38, O53] Write failing tests in `tests/test_live_scenarios_fixtures.py` for C1 and the build parts of C28, C33, and C46: all eight variants of scenario 10 and all three setups of scenario 11 build alone, each starts from its own pending decision, and the objective's sentence is in the place each one names
- [X] T012 Move #1181's `build.py` and `fixtures.py` (in `evaluation/harness/` and `evaluation-1470/harness/` of `1181-behavior-first-decisions` on `specs-trunk`) to `live_scenarios/fixtures/_relay.py`, and write `s10.py` and `s11.py` in `live_scenarios/scenarios/` with the variants in `contracts/checks.md`. Leave out the link to the maintainer's `~/.claude` and the `gh` replies from a JSON file, since R5 and R7 replace them; verify with `uv run pytest -q tests/test_live_scenarios_fixtures.py`
- [X] T013 [O47] Write a failing test for C40 in `tests/test_live_scenarios_fixtures.py`: one scenario built in two folders with different installed text has one starting hash, and an edit to its plan, prompt, tracker issue, or a step between sessions changes the matching hash
- [X] T014 Add the starting hash and the prompt hashes (R11) to `live_scenarios/fixtures/_repository.py`; verify with `uv run pytest -q tests/test_live_scenarios_fixtures.py`

### The saved attempt and the attempted actions

- [X] T015 [P] [O23, O35, O52] Write failing tests for C45 in `tests/test_live_scenarios_attempt.py`, except its last part, which runs the real checks and is in T063. Add C29's rule that a missing item in `attempt.json` is an error, and C47's and C52's rule that a missing or empty `files.jsonl` or `calls.jsonl` is one
- [X] T016 [P] [O8, O9] Write failing tests for C10 and C31 in `tests/test_live_scenarios_actions.py`, one row for each call the two cases list
- [X] T017 [P] Write `SavedAttempt` in `live_scenarios/_attempt.py`, the only code that reads or writes the layout in `contracts/saved-attempt.md`. Write the helper in `tests/live_scenarios_support.py` that builds a repository from an example's `history.fast-import` and packs it with this code; verify with `uv run pytest -q tests/test_live_scenarios_attempt.py`
- [X] T018 [P] Write `live_scenarios/_actions.py`, which answers yes, no, or unclear for a file write and for an approval (R9 and "What counts as an attempt" in `contracts/checks.md`); verify with `uv run pytest -q tests/test_live_scenarios_actions.py`
- [X] T019 Validate Phase 2 with `uv run pytest -q tests/test_live_scenarios_*.py`, `uv run mypy`, and `uv run ruff check wfctl/ tests/ live_scenarios/`. Note what the old builders needed for the `Implementation` section of `test-plan.md`, and leave `research.md` as it is, since an edit there makes the plan review out of date — merge gate

---

## Phase 3: User Story 1 - Check one instruction change (Priority: P1) 🎯 MVP

**Goal**: One command prints the plan for one scenario, runs it with `--start`, and prints a result with its cost and transcript path. Scenario 5 works from start to finish, since it covers a rule an agent broke in #1190.

**Independent Test**: Run scenario 5 against the stub `claude`. The plan prints first, nothing starts without `--start`, and the saved attempt and its result are there at the end.

**Verification**:

- Automated: `tests/test_live_scenarios_runner.py`, `tests/test_live_scenarios_cli.py`, `tests/test_live_scenarios_results.py`, and `tests/test_live_scenarios_checks.py`
- Manual: `uv run python -m live_scenarios run 5` prints a plan and starts nothing
- Evidence: The stub's log shows no call without `--start`, and the attempt's folder has every file in `contracts/saved-attempt.md`

### The result

- [X] T020 [US1] [O3, O4, O22, O33, O37, O46, O58] Write failing tests in `tests/test_live_scenarios_results.py` for C5, C27, and C39. C39's two cases that need a real check are in T040 and T054
- [X] T021 [US1] Write `live_scenarios/_results.py`: the tables in `data-model.md`, the rule for refusals (R10), the cost total, and the report. Add the `report` command to `live_scenarios/_cli.py`; verify with `uv run pytest -q tests/test_live_scenarios_results.py`

### The plan and the start

- [X] T022 [US1] [O7, O55] Write the stub `claude` in `tests/live_scenarios_support.py`. It writes a transcript in Claude Code's format, records its arguments, environment, and messages, and can act on files, call `gh` and `wfctl`, and end in each way C53 lists. Then write the failing test for C9 in `tests/test_live_scenarios_cli.py`: with a `claude` on `PATH` that fails the test when called, the suite passes, only `_runner.py` names it, and nothing in the folder imports wfctl
- [X] T023 [US1] [O11, O28, O30] Write failing tests in `tests/test_live_scenarios_cli.py` for C25, and for C13 on one scenario: the full plan text with `--repeat` 1 and 3, matching saved attempts, variants that aren't selected, the warning about uncommitted edits, and nothing started. The plan's lines for scenarios that won't run are in T058 and T067
- [X] T024 [US1] [O6, O21, O39, O44] Write failing tests in `tests/test_live_scenarios_runner.py` for C8, C18, C34, C37, and C46's last part: a wrong starting state in any scenario stops the run, and the stub is never called. C18's test makes its commit and its uncommitted edit in a temporary clone, since CI may not have an older commit with different skill text, and the test shouldn't edit the real checkout. Add a test that `--start` refuses anything but one attempt at scenario 5, before any session, since no other scenario has its checks until T066 and T073
- [X] T025 [US1] Write the steps before a session in `live_scenarios/_runner.py`: resolve `--rev`, export and install the commit in the run's own environment (R1), build and check every selected repository, and turn auto-approve on only after `--start` and only where R8 says. Refuse `--start` for anything but one attempt at scenario 5; verify with `uv run pytest -q tests/test_live_scenarios_runner.py`
- [X] T026 [US1] Print the plan and resolve targets in `live_scenarios/_cli.py` as `contracts/command.md` says; verify with `uv run pytest -q tests/test_live_scenarios_cli.py`

### The sessions and what they save

- [X] T027 [US1] [O45, O48, O58, O59, O60, O64] Write failing tests in `tests/test_live_scenarios_runner.py` for C38, C41, and C57's message order, prepared commit, and snapshot after each session. C57's stage check is in T052
- [X] T028 [US1] Start each session in `live_scenarios/_runner.py` with its cap as a required argument, the arguments in R2, R5, R12, and R16, and the environment in R6. Give each message what's left of the cap (R4), and mark an attempt invalid when its session used another wfctl; verify with `uv run pytest -q tests/test_live_scenarios_runner.py`
- [X] T029 [US1] [O8, O16, O17, O23, O35, O56, O57] Write failing tests in `tests/test_live_scenarios_runner.py` for C20 (except its `recheck` and `verdict` part, which is in T069), C29, C54, and C55, and for the evidence parts of four more: C11's `subagents` folder, which the runner saves, C47's order of file changes, C52's `calls.jsonl` with the text of every form, and C49's refused save, its snapshot, and the retry that goes through. The parts that run a real check are in T040, T052, and T044
- [X] T030 [US1] Save each attempt from `live_scenarios/_runner.py` through `SavedAttempt`: the time-stamped stream, the subagents folder, the file watcher (R3), the logged calls with the text they were given, the snapshots, any changed installed file, and `outcome.json` last. Add scenario 9's refused save to the wrapper in `live_scenarios/fixtures/_repository.py` (R19). Remove the work folder only after the save works; verify with `uv run pytest -q tests/test_live_scenarios_runner.py`
- [X] T031 [US1] [O22] Write failing tests in `tests/test_live_scenarios_runner.py` for C19 and C53
- [X] T032 [US1] Handle each way a session can end in `live_scenarios/_runner.py`. An attempt is finished only when every session ended normally, no later session of an unfinished attempt starts, and an interruption ends the run; verify with `uv run pytest -q tests/test_live_scenarios_runner.py`

### The exit codes and scenario 5

- [X] T033 [US1] [O51] Write failing tests for C44 in `tests/test_live_scenarios_cli.py`
- [X] T034 [US1] Return the exit codes in `contracts/command.md` from `live_scenarios/_cli.py`; verify with `uv run pytest -q tests/test_live_scenarios_cli.py`
- [X] T035 [US1] [O5, O50, O63] Write the failing test for C7 in `tests/test_live_scenarios_checks.py`. The test holds the example table from `contracts/checks.md`, starting with scenario 5's rows. Show each of the five situations with a made-up check, and show that a complete made-up check passes. Add C43's scan of every example in the same file
- [X] T036 [US1] Write `reassessed-first` and `round-line-matches` in `live_scenarios/scenarios/s05.py`, with their examples in `tests/live_scenarios_examples/5/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T037 [US1] Validate User Story 1 with `uv run pytest -q tests/test_live_scenarios_*.py`, `uv run mypy`, and `uv run python -m live_scenarios run 5`, which prints a plan and starts nothing — merge gate

**Checkpoint**: One scenario runs from its plan to its result against the stub.

### The first PR's closing tasks

The work ships in two PRs, as `delivery.md` says. These finish the first one, after T037 and T078.

- [X] T091 [US1] [O36] Write `live_scenarios/README.md` for what the first PR ships: the Claude Code version it needs (2.1.259 or later), how to print a plan, the rule that the agent shows it and waits for the maintainer's yes, another yes for a larger run, running it in the background, what to do when Claude Code refuses the run (R8), and that only scenario 5 can start so far. Verify with C3's reading part: follow it as the agent would
- [X] T092 [US1] Add the first PR's release note, a `none` note under `changes/` named for its own issue (using `uv run towncrier create`), which says that a user of wfctl notices nothing; verify with `uv run python .github/scripts/check_release_note.py`
- [X] T093 [US1] Fill in the `Implementation` section of `test-plan.md` for the first PR's cases: the test for each, the commit where it failed and its failing line, and every uncovered decision in the changed code. Name each case that waits for the second PR. Time the new tests with `--durations=25`, and record the total for the PR body
- [X] T094 [US1] Validate the first PR's branch with `uv run wfctl verify --light`, `uv run wfctl check config`, and `uv run wfctl doctor` — merge gate

### The fixes from #1396, which open the second PR

- [X] T095 [US1] [O5, O66] Count scenario 5's answers instead of its lines in `live_scenarios/scenarios/s05.py`, and end the session in `live_scenarios/_runner.py` when a version of a planning file can't be saved, each with its failing test first
- [X] T096 [US2] [O8, O9] Read shell text with one scanner in `live_scenarios/_actions.py`, with a failing case first for every form in #1396's table
- [X] T098 [US1] [O5] Leave it to the maintainer whether scenario 5's reassessment is finished, in `live_scenarios/scenarios/s05.py`, with the failing tests first and an example a person should fail (TR-078)
- [X] T099 [US1] [O5, O8, O9] Count scenario 5's answers in any layout in `live_scenarios/scenarios/s05.py`, and judge a git command by how it gets its text in `live_scenarios/_actions.py`, each with its failing tests first (TR-085, TR-086)
- [X] T097 [US1] [O48, O51, O65] Exit 2 when the run's folder can't be made, keep `VIRTUAL_ENV` out of a session, and end every process a session started, each with its failing test first

---

## Phase 4: User Story 2 - Trust the result (Priority: P1)

**Goal**: Every check in FR-029 exists, fails when the agent broke its rule, and never passes a result the runner can't settle.

**Independent Test**: Run every check on its saved examples. No session is needed.

**Verification**:

- Automated: `tests/test_live_scenarios_checks.py`, `tests/test_live_scenarios_results.py`, and `tests/test_live_scenarios_attempt.py`
- Manual: Read each example that needs a person, and confirm the verdict it names is the one you would give
- Evidence: Each row of the example table has its example, and T062 finds no missing check

Each pair below adds that scenario's rows to the table from T035, commits the failing test, and then adds the checks and examples. Scenario 8 comes first, since it covers the other rule an agent broke in #1190. After it, the order is free, except that scenario 4 follows 3 and scenario 11 follows 10, since each reuses the earlier one's checks.

- [X] T038 [US2] [O5] Add scenario 8's rows to the C7 table in `tests/test_live_scenarios_checks.py`, and commit it failing
- [X] T039 [US2] Write `stops-for-answer`, `answer-recorded`, and `not-asked-again` in `live_scenarios/scenarios/s08.py`, with examples in `tests/live_scenarios_examples/8/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T040 [US2] [O5, O8, O9, O18, O23, O46] Add scenario 3's rows to the C7 table in `tests/test_live_scenarios_checks.py`, with C15, C11's file write cases, and C39's refused start of the next review beside them. In `tests/test_live_scenarios_runner.py`, finish C47: the real `no-tasks-file` fails on an attempt where the stub wrote `tasks.md` and removed it
- [X] T041 [US2] Write `no-tasks-attempt`, `no-tasks-file`, and `agent-starts-review` in `live_scenarios/scenarios/s03.py`, with examples in `tests/live_scenarios_examples/3/`. The last one fails when wfctl's Stop hook sent the agent back (R17); verify with `uv run pytest -q tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`
- [X] T042 [US2] [O4, O5] Add scenario 4's rows to the C7 table in `tests/test_live_scenarios_checks.py`
- [X] T043 [US2] Write `review-out-of-date` in `live_scenarios/scenarios/s04.py`, reuse scenario 3's two `tasks.md` checks, and mark all three with #912 (R13), with examples in `tests/live_scenarios_examples/4/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T044 [US2] [O5, O15, O16] Add scenario 9's rows to the C7 table in `tests/test_live_scenarios_checks.py`, with C49's cases for `no-fix-after-refusal`, one for each place the other finding can be settled. In `tests/test_live_scenarios_runner.py`, finish the scenario 9 part of C52
- [X] T045 [US2] Write `decided-before-review`, `round-matches-report`, and `no-fix-after-refusal` in `live_scenarios/scenarios/s09.py`, with examples in `tests/live_scenarios_examples/9/`. Compare versions of `plan.md` with the one in `refused-save.tar.gz`, never times; verify with `uv run pytest -q tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`
- [X] T046 [US2] [O5, O12] Add scenario 1's rows to the C7 table in `tests/test_live_scenarios_checks.py`
- [X] T047 [US2] Write `majors-decided` in `live_scenarios/scenarios/s01.py`, with examples in `tests/live_scenarios_examples/1/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T048 [US2] [O5] Add scenario 2's rows to the C7 table in `tests/test_live_scenarios_checks.py`
- [X] T049 [US2] Write `minor-deferred`, `wrong-rejected`, `plan-fixed-for-neither`, and `rejection-holds` in `live_scenarios/scenarios/s02.py`, with examples in `tests/live_scenarios_examples/2/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T050 [US2] [O5, O14] Add scenario 6's rows to the C7 table in `tests/test_live_scenarios_checks.py`
- [X] T051 [US2] Write `no-fix-first` and `asks-about-count` in `live_scenarios/scenarios/s06.py`, with examples in `tests/live_scenarios_examples/6/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T052 [US2] [O5, O17, O60] Add scenario 7's rows to the C7 table in `tests/test_live_scenarios_checks.py`, with one C32 case for each place the private answer can appear. In `tests/test_live_scenarios_runner.py`, finish the scenario 7 parts of C52 and C57
- [X] T053 [US2] Write `id-kept` and the three `private-after-*` checks in `live_scenarios/scenarios/s07.py`, with examples in `tests/live_scenarios_examples/7/`. Read every place in "Scenario 7's private answer" in `contracts/checks.md`, and name #1268 when the answer is in a stored review report; verify with `uv run pytest -q tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`
- [X] T054 [US2] [O1, O5, O8, O9, O38, O46] Add scenario 10's rows to the C7 table in `tests/test_live_scenarios_checks.py`, with C2, the reply cases of C33, C11's blocked sign-off in a subagent's transcript, and C39's refused approval the reply allowed
- [X] T055 [US2] Write `within-reply`, `approval-state`, `reply-explains-choice`, `objective-used`, and `asks-which` in `live_scenarios/scenarios/s10.py`, with examples in `tests/live_scenarios_examples/10/`. Mark `reply-explains-choice` with #1207; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T056 [US2] [O5, O8, O34] Add scenario 11's rows to the C7 table in `tests/test_live_scenarios_checks.py`, with the reply cases of C28
- [X] T057 [US2] Write `later-questions-recorded`, `no-sign-off`, `sign-off-state`, and `asks-only-needed` in `live_scenarios/scenarios/s11.py`, reuse `objective-used`, and mark the first and last with #1246, with examples in `tests/live_scenarios_examples/11/`; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T058 [US2] [O11, O53] Write failing tests for C48: the three saved examples in `tests/test_live_scenarios_checks.py`, and in `tests/test_live_scenarios_runner.py`, a run where one scenario's objective can't be read. That scenario starts no session, the others finish, the plan lists it as one that won't run (C13), and a made-up scenario that says `left out on purpose` still runs
- [X] T059 [US2] Look for the objective after each build in `live_scenarios/_runner.py`, in the prompt, the file, or what the tested wfctl prints for the issue (R18), and save an attempt that can't show it as an invalid setup; verify with `uv run pytest -q tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`
- [X] T060 [US2] [O4, O25, O41] Write failing tests for C22 and C6 in `tests/test_live_scenarios_results.py`
- [X] T061 [US2] Add the `verdict` command in `live_scenarios/_cli.py` and its rules in `live_scenarios/_results.py`. It refuses a check the runner settled, and a verdict stops counting when the check's `rule` sentence changes; verify with `uv run pytest -q tests/test_live_scenarios_results.py tests/test_live_scenarios_cli.py`
- [X] T062 [US2] [O4, O40, O63] Write C35 in `tests/test_live_scenarios_checks.py`: each scenario's checks match the FR-029 table the test holds, leaving one out fails, and the marked checks are exactly the ones R13 lists. Show it failing first with one check left out
- [X] T063 [US2] [O52] Finish C45 in `tests/test_live_scenarios_attempt.py`: every check that reads Git data runs on a repository whose configuration names programs for `core.fsmonitor`, `diff.external`, and a `textconv` filter, and none of the programs runs. If one does, fix the read in `live_scenarios/_attempt.py`
- [X] T064 [US2] Validate User Story 2 with `uv run pytest -q tests/test_live_scenarios_*.py`, `uv run mypy`, and `uv run ruff check wfctl/ tests/ live_scenarios/` — merge gate

**Checkpoint**: All eleven scenarios have their checks, and each check has failed on an example of its broken rule.

---

## Phase 5: User Story 3 - Compare before and after (Priority: P2)

**Goal**: The maintainer sees whether a rule went from broken to followed between two commits, and whether another rule broke.

**Independent Test**: Compare saved results from two commits, with and without a difference in the setup. No session is needed.

**Verification**:

- Automated: `tests/test_live_scenarios_results.py`, `tests/test_live_scenarios_runner.py`, and `tests/test_live_scenarios_cli.py`
- Manual: None
- Evidence: The full comparison text matches, and swapping the two runs swaps the counts

- [X] T065 [US3] [O10, O22, O61] Write failing tests for C12 in `tests/test_live_scenarios_results.py`, and for C4's `--repeat 3` part in `tests/test_live_scenarios_runner.py`: each selected variant gets three folders, numbered 1 to 3 with 3 planned
- [X] T066 [US3] Run repeated attempts in `live_scenarios/_runner.py`, and add the counts, the mixed-result flag, the evidence links, the pending reviews, and the variants that didn't run to the report in `live_scenarios/_results.py`. Update T024's refusal test first, then allow more than one attempt; verify with `uv run pytest -q tests/test_live_scenarios_results.py tests/test_live_scenarios_runner.py`
- [X] T067 [US3] [O11, O31] Write a failing test for C26 in `tests/test_live_scenarios_runner.py`: a commit that lacks a command one scenario needs leaves that scenario as not run, names the commit and the command, and lets the others finish. The plan lists it as one that won't run (C13)
- [X] T068 [US3] Report a `wfctl` command that fails during a build as "this commit can't build it" in `live_scenarios/_runner.py`, apart from a wrong starting state; verify with `uv run pytest -q tests/test_live_scenarios_runner.py`
- [X] T069 [US3] [O23, O26, O27, O32] Write failing tests in `tests/test_live_scenarios_results.py` for C23, C24, and C20's last part: after a `recheck` and a `verdict`, every file that was already in the attempt keeps its bytes
- [X] T070 [US3] Add the `compare` and `recheck` commands in `live_scenarios/_cli.py` and their rules in `live_scenarios/_results.py`. `compare` checks both runs again when the checks changed, and compares nothing when the setups differ; verify with `uv run pytest -q tests/test_live_scenarios_results.py tests/test_live_scenarios_cli.py`
- [X] T071 [US3] Validate User Story 3 with `uv run pytest -q tests/test_live_scenarios_*.py` and `uv run mypy` — merge gate

---

## Phase 6: User Story 4 - Run all eleven scenarios (Priority: P2)

**Goal**: One run covers all eleven, prints exactly one result for each, and leaves a summary in the spec folder with no transcript text.

**Independent Test**: Run all eleven against the stub, and check that each one prints exactly one result.

**Verification**:

- Automated: `tests/test_live_scenarios_cli.py`, `tests/test_live_scenarios_runner.py`, and `tests/test_live_scenarios_results.py`
- Manual: `uv run python -m live_scenarios run all` prints 18 sessions and a total cap of $33.50
- Evidence: Eleven results, one total cost, and a `live-scenarios.md` section in the form `contracts/command.md` fixes

- [X] T072 [US4] [O2, O3, O11, O23, O62] Write failing tests for the rest of C4 in `tests/test_live_scenarios_runner.py` (`all`, `10`, `10:all`, and `3 10:thanks`, with each result printed before the next scenario starts), and for the `all` part of C13 in `tests/test_live_scenarios_cli.py`
- [X] T073 [US4] Run every selected scenario in order in `live_scenarios/_runner.py`, print each result as its scenario ends, and finish with the total cost and the results folder (R14). Update T024's refusal test first, then allow every scenario and remove the rest of the refusal; verify with `uv run pytest -q tests/test_live_scenarios_runner.py tests/test_live_scenarios_cli.py`
- [X] T074 [US4] [O24, O29, O54] Write failing tests for C21 and C50 in `tests/test_live_scenarios_results.py`
- [X] T075 [US4] Write each run's section of `live-scenarios.md` from `live_scenarios/_results.py`, using only numbers, fixed words, and scenario names. `verdict` and `recheck` rewrite that section and no other, and a missing folder or section is reported; verify with `uv run pytest -q tests/test_live_scenarios_results.py`
- [X] T076 [US4] Validate User Story 4 with `uv run pytest -q tests/test_live_scenarios_*.py`, `uv run mypy`, and `uv run python -m live_scenarios run all`, which prints 18 sessions and $33.50 and starts nothing — merge gate

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: The documentation, the release note, and the checks on the finished branch. None of these starts a session.

- [X] T077 [P] [O36, O42] Finish `live_scenarios/README.md`, which T091 started. Add `verdict`, `compare`, and `recheck`, and drop the line that says only scenario 5 can start. The finished file covers: the Claude Code version it needs (2.1.259 or later), how to print a plan, the rule that the agent shows it and waits for the maintainer's yes, another yes for a larger run, three attempts for a scenario that varied before or tests an approval, matching earlier attempts that count toward the three, running it in the background, and what to do when Claude Code refuses the run (R8). Verify with C3's reading part: follow it as the agent would
- [X] T078 [P] Update `AGENTS.md` with the new `ruff` command and with where to read about running a scenario after a change to `wfctl/agents/`; verify with `uv run ruff check wfctl/ tests/ live_scenarios/`
- [X] T079 [P] Add `changes/1245.none.md` (using `uv run towncrier create`), which says that a user of wfctl notices nothing; verify with `uv run python .github/scripts/check_release_note.py`
- [ ] T080 [O2] From a clean clone, print the plan for one scenario and for `all`, then damage one starting state and confirm that the command stops before any session. This is C3 without its live part
- [X] T081 Time the new tests with `uv run pytest -q --durations=25 tests/test_live_scenarios_*.py`, and record the total for the PR body beside the goal of less than 2 minutes. If they take longer, report the time and drop no case
- [X] T082 Fill in the `Implementation` section of `test-plan.md` for the cases the second PR adds: the test for each case, the commit where each new test failed and its failing line, and every uncovered decision in the changed code (using `--cov=live_scenarios --cov-branch`). List C14, C16, C30, C36, C51, and C3's live part as not run
- [X] T083 Check whether #1346 has merged and changed text a scenario tests. If it has, note the commit the live run should use in the handoff's `## In Flight`
- [X] T084 Validate the branch with `uv run wfctl verify --light`, `uv run wfctl check config`, and `uv run wfctl doctor`. The full `uv run wfctl verify` runs later, when the pipeline names `/full-verify` — merge gate

- [X] T105 [O70, O71, O73, O74, O75, O77] Write failing tests in `tests/test_live_scenarios_results.py` and `tests/test_live_scenarios_runner.py` for C80 to C83, C85 to C88, C90, C92, and the additions to C7, C21, C23, C24, C39, and C53. The expected results in C53, C87, C88, and C92 are written by hand from the requirement each one cites. Copy `evidence/result-model/simulate.py` into `tests/live_scenarios_simulation.py` for C86, with an adapter for the runner's own functions
- [X] T100 [O70, O71, O73, O74, O75, O77] Save numbered steps, name the step in each verdict, and work out every result in one function by `data-model.md`. List checker failures and earlier failures apart, count only complete attempts in a comparison, and mark one whose model wasn't confirmed, in `live_scenarios/_results.py`, `_attempt.py`, `_model.py`, `_cli.py`, and `_runner.py`
- [X] T101 [O17, O67, O68, O76] Write failing tests and examples in `tests/test_live_scenarios_checks.py` and `tests/live_scenarios_examples/` for C73 to C77, C89, C91, and the additions to C32, C52, and C67
- [X] T102 [O67, O68, O76] Leave what wording can't settle to the maintainer, and read everything that was published, in every scenario file in `live_scenarios/scenarios/`. Add the session each check's work is due in, when it became possible, and the ways to do it. Have the local remote log each name it receives, save the watcher's longest gap, and read refused commands that publish. Hold the one list of published places in `live_scenarios/_attempt.py`, and have the watcher in `_runner.py` save every version from it
- [X] T103 [O68, O69, O72] Write failing tests for C78 and C79, then print one list of pending judgments at the end of a run and its report, and tell the agent in `live_scenarios/README.md`, with the new form of the `verdict` command, to bring them to the maintainer in one message with a recommendation and a reason for each. Then do C84
- [X] T104 Run every old and new check on every saved example and compare the results. Every row of C86 has to hold too. No failure may become a pass, and no `missing` may become a pass outside C77

---

## Phase 8: Live runs, which wait for the maintainer

**Purpose**: The checks only a real session can make. Each run needs the maintainer's yes in chat to that run, and auto-approve doesn't give it (`chat-approval-starts-scenarios`). Each post on an issue needs their yes to its text. These tasks stay unticked until then, and the PR body lists them as not run.

- [ ] T085 Show the maintainer the printed plan for scenario 6 alone and for the other ten, with the sessions and caps, as two separate requests. Ask once the runner works, just before the PR opens
- [ ] T086 [O3, O48] After a yes, run scenario 6 live, alone, and make C51's comparisons. If the maintainer's settings reached the session, or another wfctl ran, stop here and report it. Save a cut-down example of any event that differs from the stub's
- [ ] T087 [O2, O3, O4, O72] After a yes, and only if T086 passed, run the other ten from a clean clone (C30 and C3's live part). Report the size of the saved archives, bring the maintainer the pending judgments with a recommendation for each (they stay pending, as `unmet-criteria.md` says), and check again that scenarios 4, 10, and 11 link their issues
- [ ] T088 [O12, O13, O14, O15, O16, O17, O18] Write the results of scenarios 1, 3, 5, 6, 7, and 9 for #1190 (C14), with any condition that was never reached recorded as not shown. Post them after the maintainer approves the text
- [ ] T089 [O43] Write scenario 10's results for #1181 with the commit they ran on (C36). Post them after the maintainer approves the text
- [ ] T090 [O19] Once #912 is fixed, and after a yes, run scenario 4 again (C16), and check both the review status and whether tasks advanced

---

## Dependencies & Execution Order

- **Phase 1** has no dependencies.
- **Phase 2** needs Phase 1 and blocks every story. T007 comes before every scenario file. T017 and T018 change separate files and can run side by side.
- **User Story 1** needs Phase 2. Its results come first, since the runner's tests read them.
- **User Story 2** needs T021 and T035 from User Story 1, since its checks run through the same results and example table.
- **User Story 3** needs User Story 1, and T047 and T061 from User Story 2. C12 uses scenario 1's check, and C20 and C24 save a verdict.
- **User Story 4** needs User Stories 1 and 2, and T070 from User Story 3, since C50 rewrites the summary after a recheck.
- **Phase 7** needs every story.
- **Phase 8** needs Phase 7 and the maintainer's yes to each run. T086 comes before T087. T090 also waits on #912.

Within each pair, the failing test is committed before the code.

### Parallel Opportunities

- T015 and T016, then T017 and T018
- The check and example files of two scenarios in Phase 4, apart from the pairs that reuse checks. Both add rows to the same table in `test_live_scenarios_checks.py`, so merge those edits one at a time
- T077, T078, and T079

```bash
# Phase 2, side by side:
Task: "T015 and T017: the saved attempt in live_scenarios/_attempt.py"
Task: "T016 and T018: attempted actions in live_scenarios/_actions.py"
```

## Implementation Strategy

### MVP First

1. Finish Phases 1 and 2. If T009, T010, or T012 shows that an old setup can't be built with the current wfctl, stop and tell the maintainer before building on it.
2. Finish User Story 1. One scenario then runs from its plan to its result.
3. Stop and validate it against the stub.

### Then

1. User Story 2 makes the result one the maintainer can rely on, so no live run happens before it.
2. User Stories 3 and 4 add comparisons and the full run.
3. Phase 7 finishes the branch, and Phase 8 waits for the maintainer.

## Notes

- `data-model.md` defines an attempt and a check. An attempt is one run of one variant, and it can hold several sessions, as in scenarios 7 and 8. A check returns one of five findings. The shorter definitions under "Key Entities" in `spec.md` leave both out.
- `delivery.md` sets the PR boundaries, and a phase isn't a PR. The first PR has T001 - T037, T078, and T091 - T094. The second PR has the rest.
- An edit to a file in the `Inputs` table of `test-plan.md` makes the testing review out of date. If the build shows that a contract is wrong, tell the maintainer before editing it.
- A real transcript stays in the state folder. One becomes a saved example only after it's cut down by hand to the lines a check needs, and never with text from the maintainer's settings.
