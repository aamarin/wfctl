# Tasks: Live scenario results never save a secret

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `test-plan.md`, and the accepted records `scenario-secrets-removed-first` and `scenario-results-kept-with-state`

**Before any task starts:** the maintainer approves implementation. They haven't yet. Installing gitleaks on their machine and starting a live scenario run each need a separate yes.

**Tests**: Each test task is committed, and seen failing, before the task that makes it pass. `C` and `O` IDs are the cases and obligations in `test-plan.md`. Every made-up secret is built at run time, so no test file holds text that a scanner would report. No test uses a real credential or starts an agent session.

**Where files disagree**, `plan.md` § What this replaces in the other planning files applies. For example, the run needs `pkill` and not `setpriv`.

## Review findings these tasks carry

On 2026-12-30, the maintainer moved the last three plan review findings into these tasks, with no change to the test plan and no new plan review. Each one stays listed here until the code review confirms it.

| Finding | Priority | What it asks for | Tasks |
| --- | --- | --- | --- |
| PR-041 (TR-028, left from PR-038 / TR-026) | MAJOR | C58 covers every layout of a split login: text around it, all three base64 alignments, and both kinds of line break. Traces to AC2 and FR-004 | T008, T017, T014, T020, T066 |
| PR-039 (TR-027) | MINOR | The test for C16 names O14 as well as O13 | T025, T066 |
| PR-040 | MINOR | An ordinary web address in Claude's login file isn't treated as a piece of a login. Traces to FR-004 and FR-016 | T010, T015, T066 |

If one of them turns out to need a change to approved behavior, the architecture, or a security assumption, stop and take that decision to the maintainer.

## Phase 1: Setup

**Purpose**: Start from the current `main`, with the tools the tests need.

- [x] T001 Merge `origin/main` into the branch, and run `uv run pytest -q -n 4 tests/test_live_scenarios_*.py` to show that it passes before any change (research R13)
- [x] T002 Ask the maintainer whether gitleaks 8.30.1 can be installed on their machine, and install it only after a yes, checking the SHA-256 in research R12. Verify with `gitleaks version`
- [x] T003 Install gitleaks 8.30.1 in the `test` job of `.github/workflows/ci.yml`, and check its SHA-256 (research R12). Verify by running the step's download and checksum commands in a scratch folder once T002 has its yes, and by reading the job's result once the PR is open
- [x] T004 Add stand-ins for `gh` and for the Claude login file to `tests/live_scenarios_support.py`, with every value built at run time. Verify with `uv run pytest -q -n 4 tests/test_live_scenarios_*.py`
- [x] T005 Validate setup with `uv run ruff check wfctl/ tests/ live_scenarios/` and `uv run mypy` — merge gate

---

## Phase 2: Foundational

**Purpose**: Find a secret in every form it can take (`plan.md` § Part 1). Nothing uses the new module yet, so no run changes.

**Verification**: `uv run pytest -q tests/test_live_scenarios_secrets.py`

### Tests

- [x] T006 [O25, O30] Write the tests for which values are known secrets in `tests/test_live_scenarios_secrets.py`: C33 for variable names, and C44's sources for the Claude login, its refresh token, another service's login, and the GitHub login from both places
- [x] T007 [O3] Write the tests for the forms of a known secret in `tests/test_live_scenarios_secrets.py`: C4's forms, including base64 at all three alignments and a line `strace` split in two, and C45's limit of 8 characters
- [x] T008 [O3] (PR-041, AC2) Write the tests for a login split across lines in `tests/test_live_scenarios_secrets.py`, as separate named cases that can each fail on its own. Use a made-up login of 108 characters that neither gitleaks nor our Claude pattern knows, and encode it with the real `base64` and `xxd -p` commands:
  1. The login by itself, as C58 gives it.
  2. The login with 1 and with 2 characters before it, in both commands. With case 1, this covers all three base64 alignments.
  3. The login inside made-up environment output, with other variables before and after it, as `env | base64` and `env | xxd -p` print it.
  4. Cases 1 to 3 with line breaks as a newline, and as a carriage return and a newline.
  5. Each of those as JSON escapes it, as a transcript does.

  Each case checks that the encoded login is on more than one line, that one marker replaces the whole run, and that no encoded line of the login is left
- [x] T009 [O33] Write the tests for pieces of a login in `tests/test_live_scenarios_secrets.py`: a piece of 16 characters is removed and one of 15 stays, for C55's logins and C56's ordinary text
- [x] T010 [O33, O17] (PR-040, FR-016) Write the tests for web addresses in `tests/test_live_scenarios_secrets.py`, with a made-up login file that holds one:
  1. With a plain address such as `https://github.com/example` in the login file, ordinary GitHub addresses in the evidence stay as they are.
  2. A login in an address, such as `https://user:<token>@host` or a `?token=` parameter, is still removed whole, and so is a piece of it with 16 or more characters
- [x] T011 [O4, O6, O10] Write the tests for the gitleaks call in `tests/test_live_scenarios_secrets.py`: C39's encoded tokens, C38's settings and ignore files, and each result that `contracts/scanner.md` doesn't call finished, including C41's time limit
- [x] T012 Run `uv run pytest -q tests/test_live_scenarios_secrets.py`, check that every new test fails because the code is missing, and commit the tests. Record the failing result for T008 and T010 under `Implementation` in `test-plan.md`

### Implementation

- [x] T013 [O25, O30] Add `Known` to `live_scenarios/_secrets.py`, with the three sources in research R8 and a `repr` that shows only names; verify with T006
- [x] T014 [O3] Add `forms(value)` to `live_scenarios/_secrets.py`, with line breaks allowed anywhere inside a base64 or hexadecimal form (`plan.md` § Part 1, item 2); verify with T007 and T008
- [x] T015 [O33] Add the rule for pieces of 16 or more characters to `live_scenarios/_secrets.py` (`plan.md` § Part 1, item 6). Leave out a value only when it's a plain web address with no user, password, query, or fragment in it. `plan.md` doesn't mention this exception. The maintainer moved it here on 2026-12-30 (PR-040). The rule for whole values doesn't change, except that an address with only a host, such as `https://github.com`, isn't a secret (code review, 2026-12-30); verify with T009 and T010
- [x] T016 [O4, O6, O10] Add `live_scenarios/gitleaks.toml` and `search(texts)` to `live_scenarios/_secrets.py`, with the exact call in `contracts/scanner.md`, our own Claude pattern, and `SearchFailed`; verify with T011
- [x] T017 (PR-041) Show that the tests in T008 catch the three wrong searches in TR-028 of `testing-review.md`: one that wraps each form from its own first character, one that allows line breaks at a single base64 alignment, and one that knows only newlines. Try each in `live_scenarios/_secrets.py` without committing it, check that at least one test fails, and restore the code. Record the three results under `Implementation` in `test-plan.md`, beside the passing result for T008
- [x] T018 Validate the foundation with `uv run pytest -q tests/test_live_scenarios_secrets.py`, ruff, and mypy — merge gate

---

## Phase 3: User Story 1 - No secret reaches the synced folder (Priority: P1)

**Goal**: A secret the agent prints is replaced with a marker before anything is stored, and an attempt that can't be cleaned isn't stored.

**Independent Test**: Run a stand-in session that puts made-up secrets in every place an attempt saves, then open every stored file, archive, and Git object and search for them.

**Verification**:

- Automated: `uv run pytest -q -n 4 tests/test_live_scenarios_cleaning.py tests/test_live_scenarios_storing.py`
- Evidence: No stored file has a made-up secret, and all 247 or more saved examples come out byte for byte the same

### Tests for User Story 1

- [x] T019 [US1] [O3, O4, O6, O30] Write C3, C5, C6, C8, and C44's stored markers in `tests/test_live_scenarios_cleaning.py`: secrets in every place an attempt saves, and settings an agent wrote to turn the search off
- [x] T020 [US1] [O3, O33] (PR-041, AC2) Write C58 and C55 for a whole attempt in `tests/test_live_scenarios_cleaning.py`. For C58, put each layout from T008 in a changed file and in the transcript. The attempt is stored with the markers, and no encoded line of the login is anywhere in it
- [x] T021 [US1] [O7, O12, O17, O33] Write C9, C15, C53, C54, and C57 in `tests/test_live_scenarios_cleaning.py`: secrets in Git history, damaged objects, and leftover files under `objects/`. Check the reason that `clean` and `verify` give. T042 checks the reason in `run.json` and the printed line, which User Story 3 adds
- [x] T022 [US1] [O8, O10, O17] Write C10, C40, C46, C23, and C52 in `tests/test_live_scenarios_cleaning.py`: IDs that still match after a removal, a removal that skipped a file, and clean attempts stored byte for byte. For C46, check the reason that `verify` gives, and leave the run's record to T042
- [x] T023 [US1] [O1, O2, O5, O31] Write C1, C2, C7, and C50 in `tests/test_live_scenarios_storing.py`: what a session gets, a login renewed during a session, and text cut in the middle of a secret
- [x] T024 [US1] [O9] Write C11 in `tests/test_live_scenarios_storing.py`: another process commits the state folder every 50 ms, and no commit has text that wasn't searched
- [x] T025 [US1] [O13, O14] (PR-039) Write C16 in `tests/test_live_scenarios_storing.py`: a recommendation with a token is refused, and neither message shows the token. Name both obligations in the test's docstring, and list both beside C16 under `Implementation` in `test-plan.md`
- [x] T026 [US1] [O14] Write C17 in `tests/test_live_scenarios_storing.py`: no output of a stored run has a secret's value. T044 covers the run that fails
- [x] T027 [US1] Run `uv run pytest -q -n 4 tests/test_live_scenarios_cleaning.py tests/test_live_scenarios_storing.py`, check that each new test fails for the reason its case gives, and commit the tests. Record the failing result for T020 under `Implementation` in `test-plan.md`

### Implementation for User Story 1

- [x] T028 [US1] Add `opened(folder)` and `Unreadable` to `live_scenarios/_cleaning.py`, with every file type in `contracts/scanner.md` and the Git rules in `plan.md` § Part 2, item 5. Share `joined` from `live_scenarios/_starts.py`; verify with T021
- [x] T029 [US1] Add `clean(raw, to, known)` to `live_scenarios/_cleaning.py`, including `secret in history` and the ID replacement in research R6; verify with T019, T020, and T022
- [x] T030 [US1] Add `verify(folder, known)` and `store(clean, to)` to `live_scenarios/_cleaning.py`, with the second search and the `.partial` copy; verify with T022
- [x] T031 [US1] Replace `_DROPPED` and `_KEPT` in `live_scenarios/fixtures/_repository.py` with the list in `design.md`, give each session its own empty home, and give only `_message` the Claude token (`plan.md` § Part 4); verify with T023
- [x] T032 [US1] Collect each attempt in the run's temporary folder in `live_scenarios/_runner.py`, set `tempfile.tempdir` inside it (research R9), read the known secrets before and after each session, and store only a verified copy; verify with T023 and T024
- [x] T033 [US1] Save the text of a refused call and of an error whole in `live_scenarios/_runner.py`, shorten it only for display in `live_scenarios/_look.py` and `live_scenarios/_results.py`, and set `-s 131072` for `RECORDER` in `live_scenarios/_starts.py`; verify with C50 in T023
- [x] T034 [US1] Search a recommendation before it's saved in `live_scenarios/_cli.py`, and keep secret values out of every message; verify with T025 and T026
- [x] T035 [US1] Validate User Story 1 with `uv run pytest -q -n 4 tests/test_live_scenarios_*.py`, ruff, and mypy — merge gate

---

## Phase 4: User Story 2 - A result stays honest after a removal (Priority: P1)

**Goal**: A removal never turns a check that needed a person into a pass.

**Independent Test**: Judge each of the four trial cases before and after the removal, and find "review pending" on the first look and on a recheck.

**Verification**:

- Automated: `uv run pytest -q tests/test_live_scenarios_cleaning.py`
- Evidence: All four trial cases read "review pending" each time

### Tests for User Story 2

- [x] T036 [US2] [O15] Write C18, C19, and C49 in `tests/test_live_scenarios_cleaning.py`, with the four trial cases rebuilt as permanent tests
- [x] T037 [US2] [O16] Write C20, C21, C22, and C42 in `tests/test_live_scenarios_cleaning.py`: rechecks, `compare`, checks added later, and an earlier failure that still counts
- [x] T038 [US2] Run `uv run pytest -q tests/test_live_scenarios_cleaning.py`, check that the new tests fail, and commit them

### Implementation for User Story 2

- [x] T039 [US2] Add `changed_by_removal(raw, clean)` to `live_scenarios/_look.py`, and call it from `live_scenarios/_runner.py` while both copies exist; verify with T036
- [x] T040 [US2] Add `look_again(attempt, checks)` to `live_scenarios/_look.py`, and call it from `check_again` and from `judge` in `live_scenarios/_results.py`; verify with T037
- [x] T041 [US2] Validate User Story 2 with `uv run pytest -q -n 4 tests/test_live_scenarios_*.py`, ruff, and mypy — merge gate

---

## Phase 5: User Story 3 - A failure loses evidence, not credentials (Priority: P2)

**Goal**: When a search breaks or the runner is killed, no raw file is left, and the report says what happened and what it cost.

**Independent Test**: Break the search partway, and kill the runner at each step, while another process watches the state folder.

**Verification**:

- Automated: `uv run pytest -q -n 4 tests/test_live_scenarios_storing.py`
- Evidence: After each kill, no program from the session and no raw file is left

### Tests for User Story 3

- [x] T042 [US3] [O10, O11, O12] Write C12, C13, C41 for a whole attempt, and C48 in `tests/test_live_scenarios_storing.py`: a search or a save that fails stores nothing from the session. Add the parts of C9, C46, and C57 that read `run.json` and the printed line
- [x] T043 [US3] [O11, O22] Write C14, C30, and C47 in `tests/test_live_scenarios_storing.py`: which costs are kept, and what the report says about an attempt that wasn't stored
- [x] T044 [US3] [O32, O26, O14] Write C51, C34 after a session, and C17 for a run that fails, in `tests/test_live_scenarios_storing.py`: a session that can't be set up, evidence that can't be saved, a login that can't be read afterward, and an error that quotes a secret
- [x] T045 [US3] [O20, O21, O10] Write C28, C29, and C43 in `tests/test_live_scenarios_storing.py`: the runner is killed at each of the six steps, or stopped with Ctrl-C
- [x] T046 [US3] Run `uv run pytest -q -n 4 tests/test_live_scenarios_storing.py`, check that the new tests fail, and commit them

### Implementation for User Story 3

- [x] T047 [US3] Record each start, the fixed reason, and a valid cost in `SavedRun` in `live_scenarios/_attempt.py`, and write `started` before the first session in `live_scenarios/_runner.py`; verify with T043
- [x] T048 [US3] Handle every failure in the table in `plan.md` § Part 5 in `live_scenarios/_runner.py`, print only the reason, and add `no setup` to `_look.STOPS` in `live_scenarios/_look.py`; verify with T042 and T044
- [x] T049 [US3] Read `attempts` from `run.json` in `judge` in `live_scenarios/_results.py`, so a report says which attempts started, why one wasn't stored, and its cost; verify with T043
- [x] T050 [US3] Start the cleanup command before the first session in `live_scenarios/_runner.py`, and add `--kill-on-exit` to `RECORDER` in `live_scenarios/_starts.py` (`plan.md` § Part 5). Start gitleaks and `git cat-file` in sessions of their own in `live_scenarios/_secrets.py` and `live_scenarios/_cleaning.py`; verify with T045
- [x] T051 [US3] Kill the runner 30 times at random moments with a stand-in session, check that no program and no raw file is left (SC-004), and record the result under `Implementation` in `test-plan.md`. Then validate User Story 3 with `uv run pytest -q -n 4 tests/test_live_scenarios_*.py`, ruff, and mypy — merge gate

---

## Phase 6: User Story 4 - A run that can't be safe doesn't start (Priority: P2)

**Goal**: The maintainer hears about a missing scanner, a public repository, or an expired login before paying for a session.

**Independent Test**: Set up each problem with stand-ins for `gh`, `gitleaks`, and `claude`, and find that no session starts.

**Verification**:

- Automated: `uv run pytest -q -n 4 tests/test_live_scenarios_storing.py`
- Manual: `uv run python -m live_scenarios run 3` prints the plan and starts nothing
- Evidence: The plan names the private repository

### Tests for User Story 4

- [x] T052 [US4] [O18, O29] Write C24, C25, and C37 in `tests/test_live_scenarios_storing.py`: public addresses, addresses that can't be checked, and addresses with a login in them
- [x] T053 [US4] [O19, O27, O28] Write C26, C27, C35, and C36 in `tests/test_live_scenarios_storing.py`: a scanner or a token that fails before a run or partway through it
- [x] T054 [US4] [O26, O14] Write C34 before a session in `tests/test_live_scenarios_storing.py`: a login file that's damaged, missing, or can't be read. T044 covers it after a session
- [x] T055 [US4] Run `uv run pytest -q -n 4 tests/test_live_scenarios_storing.py`, check that the new tests fail, and commit them

### Implementation for User Story 4

- [x] T056 [US4] Add `check_scanner()` and `session_token()` to `live_scenarios/_secrets.py`, and check both before each attempt and the token before each later session in `live_scenarios/_runner.py`. Add `no login` to `_look.STOPS` in `live_scenarios/_look.py`; verify with T053
- [x] T057 [US4] Check every push address (research R11) and print the destination as `contracts/cli.md` says in `live_scenarios/_cli.py` and `live_scenarios/_runner.py`; verify with T052
- [x] T058 [US4] Stop the run when a login file exists but can't be read before a session, and say its path and nothing from it, in `live_scenarios/_runner.py`. T048 handles the same problem after a session; verify with T054
- [x] T059 [US4] Validate User Story 4 with `uv run pytest -q -n 4 tests/test_live_scenarios_*.py`, ruff, and mypy — merge gate

---

## Phase 7: Polish and review

**Purpose**: Tell the maintainer what the protection covers, and show that the change is done.

- [x] T060 [O23] Update `live_scenarios/README.md` with what is removed, what can still get through, what to do if a secret is saved, and how to install gitleaks. Verify with C31: read it against the threat model in `docs/architecture/scenario-secrets-removed-first.md`, and check that it names the pieces of a secret that can stay
- [x] T061 Add the release note `changes/1432.none.md` with `uv run towncrier create`. Verify with the release note check in `uv run wfctl verify`
- [x] T062 Time the cleaning of an attempt with 10 MB of opened text, and check that it takes under 30 seconds (`plan.md` § Technical Context). Record the time under `Implementation` in `test-plan.md`
- [x] T063 Fill in `Implementation` in `test-plan.md`: for each case, the test's name, the commit where it failed, and the commit where it passed. List PR-039, PR-040, and PR-041 with their tests
- [x] T064 [O24] Write under `Implementation` in `test-plan.md` that C32 is open, for the PR body to repeat: no test shows that a real session works with the short list of variables, the empty home, and the short-lived token. Don't start that run. It needs the maintainer's yes. Verify by reading the entry against `test-plan.md` § Completion criteria, item 4
- [x] T065 Run the steps in `quickstart.md`, then `uv run wfctl verify` and `uv run wfctl doctor` — merge gate
- [x] T066 Add the request in § What the code review must confirm to the handoff (`session-summary.md` in the folder `wfctl state-dir` prints), so the review session gives it to every code reviewer. Verify by reading it back

---

## What the code review must confirm

This happens in the review step, after the tasks are done, so it isn't a task. The PR doesn't open until it's settled.

1. An independent code reviewer confirms, from the code and the tests, that PR-041 and the finding it came from, PR-038, are resolved. They read T008, T020, and the three results T017 recorded.
2. The same review gives a result for PR-039 (T025) and PR-040 (T010 and T015).
3. The reviewers get this file, `plan-review.md`, and `testing-review.md`. The code review's report names a result for each of the three findings.
4. A finding they can't confirm stays open until it's fixed or the maintainer decides.

---

## Dependencies & Execution Order

1. Setup comes first. The tests in phase 2 need gitleaks, so they can't run on this machine until the maintainer answers T002.
2. Phase 2 blocks every story.
3. User Story 1 comes before the others, since they change the same runner and use its raw and clean copies.
4. User Stories 2, 3, and 4 each depend on User Story 1 and not on each other. They share `_runner.py` and `_look.py`, so they're done one after another.
5. `plan.md` § Order of the work builds the runner's part last. Here, it's split across User Stories 1, 3, and 4, so each story can be tested on its own, and User Story 2 comes in between. That's safe only because no live scenario runs before every phase is done.
6. Phase 7 comes last, and T066 is its last task.

No live scenario runs until every phase is done. Between phases, the runner has only part of the protection.

### Parallel opportunities

No task is marked `[P]`. The test tasks in each phase share a file, and the implementation tasks share `_secrets.py`, `_cleaning.py`, or `_runner.py`. `tests/` itself still runs on four workers.

## Implementation Strategy

1. **Smallest useful step:** phases 1 to 3. After them, secrets are removed and nothing unchecked reaches the synced folder.
2. **Not enough for a live run:** a result could still pass wrongly until User Story 2, a kill could leave raw files until User Story 3, and a run could go to a public repository until User Story 4.
3. `/speckit.decompose` decides how the work is split into PRs.
