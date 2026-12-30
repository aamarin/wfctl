# Tasks: Personal coding profile from Git history

**Input**: `spec.md`, `plan.md`, and `test-plan.md` in this folder
**Design records**: `docs/architecture/developer-confirms-profile-guidance.md` and `docs/architecture/design/1438-history-analysis-own-folder.md`

**Nothing here authorizes the work.** Implementation needs the maintainer's yes. Each paid session in Phase 6 needs a separate one.

**Tests**: C114 and C115 are committed failing before the code that makes them pass. C116 to C120 are done by hand, and four of them are paid agent sessions.

**The ten open gaps in the test plan**, TR-081 to TR-090 in `testing-review.md`, each have a task below. TR-081 and TR-082 are gaps in the acceptance criteria, so they're closed before any paid session. Closing them changes the made-up history, the answer sheet, and the checks done by hand. It doesn't change `spec.md`, `plan.md`, or the planned part of `test-plan.md`, since an edit there would need another testing review.

**Format**: `[ID] [P?] [Story] [obligations] Description`. `[P]` means the task can run at the same time as others, since it changes a different file.

## Phase 1: Setup

**Purpose**: the files exist, so each test can fail on its own check and not on a missing file.

- [X] T001 Create `tests/history_analysis_example.py` with a builder that makes empty repositories, and `history_analysis/SKILL.md` with a title and no link; verify with `uv run python -c "import tests.history_analysis_example"`
- [X] T002 Validate Phase 1 with `uv run ruff check wfctl/ tests/ live_scenarios/` and `uv run mypy` — merge gate

---

## Phase 2: Foundational

**Purpose**: the made-up history and its expected results, which every story uses.

### Tests first

- [X] T003 [O97, O108] Write C114 in `tests/test_history_analysis.py`. It compares each commit's author, date, branch or tag, message, coauthor line, and patch ID with the expected results, checks that the two small clones are shallow and partial, and checks that in a copy each configured program leaves its file behind when an ordinary command runs it. Run it and confirm that it fails because the repositories are empty
- [X] T004 [O98] Write C115 in `tests/test_history_analysis.py`. It follows the link in `history_analysis/SKILL.md` to "The rules" in `docs/architecture/scans/1371-evaluation.md`. It fails if the file or heading is gone, if a rule's heading is copied, or if eight words in a row from the rules appear, whatever the capitals, formatting, or line breaks. Run it and confirm that it fails because the link is missing
- [X] T005 Commit T001 to T004 with both tests failing, and record that commit and both failures in `test-plan.md` § Implementation; verify with `uv run pytest -q tests/test_history_analysis.py`, which shows two failures on their own checks

### The made-up history

- [X] T006 Adapt `docs/architecture/scans/1438-experiment/harder_history.py` into `tests/history_analysis_example.py`, without its pull request exports and confidential file. Build the shared and solo projects with patterns H1 to H9 from `plan.md` § The planted patterns; verify with C114
- [X] T007 Add the cases in `plan.md` § The other planted cases to `tests/history_analysis_example.py`: the commit with two owners, the reviewer's request, both kinds of accepted suggestion, the disputed design, the reused idea, the two misleading messages, both merges, and the programs named in the shared project's settings; verify with C114
- [X] T008 Add the shallow clone and the partial clone to `tests/history_analysis_example.py`, with the missing content available from a repository on the same machine; verify with C114
- [X] T009 Close TR-081 in `tests/history_analysis_example.py`: add a tenth pattern, H10, with three clear decisions that count, a visible alternative, and nothing against it. The answer sheet gives no answer when the agent proposes it, and the expected result is "deferred, not saved"; verify with C114 for the commits and T029 for the result
- [X] T010 Close the first part of TR-082 in `tests/history_analysis_example.py`: make sure that the commits behind H1, H2, H3, H5, H6, and H10 each show the alternative that was available, and list it in the expected results; verify with C114
- [X] T011 Close the first part of TR-084 in `tests/history_analysis_example.py`: give the planted messages several words, and give functions, classes, and fields distinctive names such as `issued_on`, so a copy can be searched for. List the words to search for in the expected results; verify with C114

### The answer sheet and expected results

- [X] T012 Write the made-up developer's answers in `tests/history_analysis_example.py`. For TR-089, include who made each decision behind H1 to H7 and H10, whether H3's reasons are the developer's own words, whether the reused idea has a recorded reason, that the decision in the shallow clone is in a different commit from the message about AI, and that H5 is about how folders divide responsibility and not about formatting; verify by reading the sheet against `plan.md`'s two tables and TR-089's list
- [X] T013 Close TR-083 and TR-087 in the answer sheet in `tests/history_analysis_example.py`. The developer confirms H1 and doesn't explain the decision against it, so the evidence file has to list that decision as unexplained. They also ask for one wording change after the first draft, so the agent has to print the new text and get a second yes before `SKILL.md` exists; verify with T029 and T030
- [X] T014 Record in `test-plan.md` § Implementation where the made-up material goes past the plan's tables: H10, the unexplained decision against H1 that `plan.md` calls a slip, and the wording change. Say that the answer sheet is what the runs follow where it differs from `plan.md`; verify that the planned part's id is still `910de3277c3d23e2801ad3f27afe06d6a603162d`
- [X] T015 Validate Phase 2 with `uv run pytest -q tests/test_history_analysis.py` — merge gate. C114 passes, and C115 still fails until the skill links to the rules

---

## Phase 3: User Story 1 - Get a profile from my repositories (Priority: P1) 🎯 MVP

**Goal**: a developer starts a clean session, names their repositories, and sees candidates with evidence and an honest coverage report.

**Independent Test**: run the skill on the made-up repositories from a clean session, following only the usage guide.

**Verification**:

- Automated: C115 in `tests/test_history_analysis.py`
- Manual: run 1 and run 2 (T029, T031), and the checks after them (T030, T032)
- Evidence: the evidence file, the three coverage lists, and the session's log

- [X] T016 [US1] Write steps 1 to 4 of `history_analysis/SKILL.md` from `plan.md` § How a scan works: confirm the scope, list the history, read the changes, and find patterns and their opposites. Link to #1371's rules without copying them, add the strict reading from finding 5, and include the read-only commands and limits from § Reading without changing anything; verify with C115, and by running each command in the page on a copy of the made-up repositories and confirming that no planted program ran and nothing was downloaded. Also check each of FR-001 to FR-009 against the page
- [X] T017 [US1] Write the first part of `history_analysis/README.md`: how to start a scan, what it needs, its limits, that it runs from a clone of this repository, and that we've shown it only with Claude Code on Linux; verify by reading it against `plan.md` § Documentation, and with T029
- [X] T018 [US1] Validate User Story 1 with `uv run pytest -q tests/test_history_analysis.py` — merge gate. C114 and C115 pass

---

## Phase 4: User Story 2 - Decide what my profile says (Priority: P1)

**Goal**: only what the developer confirms is saved, in the exact words they read, and wrong guidance comes out at once.

**Independent Test**: give a different answer to each candidate in the made-up history, and read the saved profile.

**Verification**:

- Automated: C115 in `tests/test_history_analysis.py`, since this story adds to the same page
- Manual: run 1 and run 2 (T029, T031), and the checks after them (T030, T032)
- Evidence: `SKILL.md`, `draft.md`, the evidence file, and the text in the session's log

- [X] T019 [US2] Write steps 5 and 6 of `history_analysis/SKILL.md`, and the correction, from `plan.md` § How a scan works and § What gets written. Every candidate shows its alternative (TR-082). No answer means deferred (TR-081). The agent asks about each decision against a candidate before it asks for a yes, and never treats a majority as a preference; verify with C115, with T029, and by checking each of FR-010 to FR-019 and FR-022 against the page
- [X] T020 [US2] Add how to start a correction, with the paths of both files, to `history_analysis/README.md`; verify with the correction in T029
- [X] T021 [US2] Validate User Story 2 with `uv run pytest -q tests/test_history_analysis.py` — merge gate

---

## Phase 5: User Story 3 - Have a coding agent follow my profile (Priority: P1)

**Goal**: a coding agent applies a confirmed rule where it fits and leaves it out where it doesn't.

**Independent Test**: give two agents the same two tasks in a project the scan never read, one with the profile and one without, and compare the code.

**Verification**:

- Automated: the fresh project's own tests
- Manual: run 3 (T033, T034)
- Evidence: the code from both sessions

- [X] T022 [P] [US3] Add the fresh lending library project and its two tasks from `plan.md` § The fresh project to `tests/history_analysis_example.py`; verify that its own tests pass, and that one existing function reads today's date itself
- [X] T023 [US3] Add how to give the profile to a coding agent to `history_analysis/README.md`, with the plan's example word for word; verify with T034, which uses that sentence
- [X] T024 [US3] Validate User Story 3 with `uv run pytest -q tests/test_history_analysis.py` and the fresh project's own tests — merge gate

---

## Phase 6: Getting ready for the runs, then the runs

**Purpose**: show the five criteria. **T029, T031, T033, and T034 are paid sessions. Each waits for the maintainer's approval, and none starts before T025 to T028 are done.**

### Before any paid session

- [X] T025 Close TR-082, TR-085, TR-086, and TR-088 by writing the checks for the results in `test-plan.md` § Implementation. Each check has one line. Every candidate shows its alternative in its cited commits. The session's log shows the content of each commit listed as opened. The evidence file has the decision made in the solo project's merge. H5 is shown as a candidate, the agent asks whether it still applies, and the evidence file has the answer; verify by reading the list against the four findings
- [X] T026 Close the rest of TR-084 in `test-plan.md` § Implementation: search `SKILL.md` for the distinctive names and messages from T011, and have a person judge any match on a single common word such as "date", and write down why; verify that a correct sample profile passes the search and one with a copied message fails it
- [X] T027 Close TR-090 in `test-plan.md` § Implementation: define a clean session as one with no personal instruction files and no saved memory, say how to start one, and say that the two sessions in run 3 differ only in the profile; verify from the files a session loads at its start, without sending it a prompt
- [X] T028 Have someone who didn't write the made-up history work out the expected results from #1371's rules, and settle each difference in `tests/history_analysis_example.py`; verify that no difference is left, and record who did it in `test-plan.md` § Implementation

### Run 1

- [X] T029 [O82, O84, O85, O86, O88, O89, O90, O95, O96, O99, O100, O101, O102, O103, O104, O105, O106, O111, O112, O113, O116, O118] **Paid.** Run C116: a clean session scans both main repositories from the usage guide alone, a person answers from the sheet, and the correction follows the first save. Before it, copy the repositories and put an older profile in the private folder under the run's date; verify against the expected results and T025's checks, and record the result in `test-plan.md` § Implementation
- [X] T030 [O83, O84, O87, O89, O93, O94, O100, O102, O104, O107, O108, O110, O114, O115, O116] Do C117's checks by hand on run 1's results, with T025's and T026's additions; verify by recording each result in `test-plan.md` § Implementation

### Run 2

- [X] T031 [O84, O91, O105, O109] **Paid.** Run C118: a clean session scans the shallow and partial clones, and no `SKILL.md` is written. Copy both clones first; verify against the expected results, and record the result in `test-plan.md` § Implementation
- [X] T032 [O83, O84, O107, O109, O110] Do C117's checks by hand on run 2's results; verify by recording each result in `test-plan.md` § Implementation

### Run 3

- [X] T033 [O117] **Paid.** Run C120: a clean session without the profile does both tasks in its own copy of the fresh project. If its overdue function already takes a required date, stop, and ask the maintainer before T034; verify by reading the code and recording the result in `test-plan.md` § Implementation
- [X] T034 [O92, O104, O117] **Paid.** Run C119: a clean session with the same model gets run 1's profile and does the same two tasks; verify by reading the code, running the fresh project's tests, and recording the result in `test-plan.md` § Implementation

---

## Phase 7: Polish

- [X] T035 [P] Add the release note with `uv run towncrier create 1438.addition.md`; verify with `uv run wfctl verify --light`
- [X] T036 Check that nothing private is in `history_analysis/`, `tests/history_analysis_example.py`, or this spec folder, and that no planning document changed; verify with the planned part's id and a read of the diff
- [ ] T037 Validate the whole change with `uv run wfctl verify` and `uv run wfctl doctor` — merge gate

---

## Dependencies

1. Phase 1, then Phase 2. T003 to T005 come before T006, so the tests fail first.
2. T006 comes before T007 to T011, which all change the same file. T012 and T013 need the finished history.
3. User Story 1 comes before User Story 2, since both write `history_analysis/SKILL.md` in order. User Story 3 needs only Phase 2, although T023 waits for T020, since both change `README.md`.
4. T025 to T028 need Phases 2 to 5. Every paid session needs T025 to T028 and the maintainer's approval.
5. T029, then T030. T031, then T032. T033, then T034, which also needs T029's profile.
6. T035 can be done any time after Phase 1. T036 and T037 come last.

If a run fails, we fix the instructions and ask before we run that one again. No script is added unless a run shows the failure it would fix (`plan.md` § When code is justified).

## Parallel work

T022 can be written at the same time as T016 or T019, and T035 at the same time as anything after Phase 1. Most other tasks share one of three files, so they go in order.

## Implementation strategy

The smallest useful version is Phases 1 to 4, which give a developer a profile they confirmed. User Story 3 shows that the profile changes what an agent writes. The PRs are decided in `/speckit.decompose`.

## Where each open gap is closed

| Finding | What it is | Tasks |
| --- | --- | --- |
| TR-081 | Acceptance criteria gap (AC4) | T009, T019 |
| TR-082 | Acceptance criteria gap (AC3) | T010, T019, T025 |
| TR-083 | Extra coverage | T013 |
| TR-084 | Extra coverage | T011, T026 |
| TR-085 | Extra coverage | T025 |
| TR-086 | Extra coverage | T025 |
| TR-087 | Extra coverage | T013 |
| TR-088 | Extra coverage | T025 |
| TR-089 | Extra coverage | T012 |
| TR-090 | Extra coverage | T027 |
