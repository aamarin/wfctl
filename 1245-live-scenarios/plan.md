# Implementation Plan: Keep the live agent scenarios as regression tests

**Branch**: `1245-live-scenarios` | **Date**: 2026-12-24 | **Spec**: `spec.md`
**Input**: Feature specification from `spec.md`

## Summary

A maintainer who changes wfctl's agent instructions runs one command and sees which rules agents still follow. The command replays eleven situations in throwaway repositories, saves each attempt in full, and checks it.

The code goes in a top-level `live_scenarios/` folder that isn't shipped. The runner starts sessions and saves attempts. The checks read only a saved attempt, so the test suite runs them on saved examples and starts no session. Most of the work is moving the starting repositories from #1190 and #1181 into one form, and writing the checks with their examples.

## Technical Context

**Language/Version**: Python 3.11 and later, the same as wfctl

**Primary Dependencies**: The standard library only. The runner calls `git`, `uv`, `wfctl`, and `claude` as programs

**Storage**: Files in `.live-scenarios` in the project's state folder, and `live-scenarios.md` in the spec folder

**Testing**: `pytest` with a stand-in `claude` on `PATH`, plus `ruff` and `mypy` on the new folder

**Target Platform**: Linux and macOS, with Claude Code 2.1.259 or later, which added `--permission-prompts`

**Project Type**: A development tool in the wfctl repository, run with `uv run python -m live_scenarios`

**Performance Goals**: The new tests add less than 2 minutes to the suite. Most starting repositories are built once for each test session, and copied

**Constraints**: No test starts a session. Every session has a cap. The folder doesn't import wfctl. Transcripts never reach a public place. The simplest shape that meets these wins

**Scale/Scope**: Eleven scenarios with 20 variants, 18 sessions in a default run, and one user

## Constitution Check

_GATE: Checked before research, and again after the design. Both passed._

This repository has no constitution, so the gates after the first three come from `AGENTS.md` and the accepted records.

- [x] **Validation plan exists.** `uv run pytest -q`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run mypy`, `uv run wfctl doctor`, `uv run wfctl check config`, a full `uv run wfctl verify`, and the cases in `test-plan.md`.
- [x] **Complexity is justified.** There's no new dependency. The one new abstraction, the saved attempt, is the level-3 decision in `docs/architecture/design/1245-checks-read-saved-attempts.md`.
- [x] **Ownership is stated.** "Who works out what" in `data-model.md` covers each value.
- [x] **A failing test comes first** (`testing-policy`). Each phase below commits its tests before its code.
- [x] **The user's install isn't touched** (`agreed-scope.md`, constraint 4). R1 installs the tested commit in the run's own folder.
- [x] **A yes in chat starts a run** (`chat-approval-starts-scenarios`). Auto-approve is turned on only after `--start` (R8).
- [x] **Full results stay private** (`scenario-results-kept-with-state`). The summary is built from numbers and fixed words only.
- [x] **An invalid setup isn't graded as the agent's behavior** (`agreed-scope.md`, constraint 5). R18 checks the objective before a session starts.
- [x] **The change commits a release note** (`change-carries-release-note`). It's `changes/1245.none.md`, since a user of wfctl notices nothing.

## Project Structure

### Documentation (this feature)

```text
1245-live-scenarios/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── command.md
│   ├── saved-attempt.md
│   └── checks.md
├── test-plan.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
live_scenarios/
├── README.md            # how to run it, and the rule about the maintainer's yes
├── __init__.py
├── __main__.py          # calls the command line
├── _cli.py              # arguments, the plan, and exit codes
├── _runner.py           # installs the commit, prepares repositories, and starts sessions
├── _attempt.py          # SavedAttempt: writes and reads the saved layout
├── _actions.py          # decides whether a call tried to write a file or approve something
├── _results.py          # results, reports, comparison, verdicts, and the summary
├── _model.py            # Scenario, Variant, Session, Check, and Finding
├── fixtures/
│   ├── _repository.py   # git, the local tracker, the stand-in gh, and installing skills
│   ├── _ledger.py       # #1190's repository, for scenarios 1 to 9
│   └── _relay.py        # #1181's repository, for scenarios 10 and 11
└── scenarios/
    ├── __init__.py      # the list of all eleven
    └── s01.py … s11.py  # one file for each

tests/
├── live_scenarios_examples/<scenario>/<check>/<case>/
├── live_scenarios_support.py              # the stand-in claude, and packing examples
└── test_live_scenarios_{actions,attempt,checks,cli,fixtures,results,runner}.py
```

Files outside the new folder that change:

| File | Change |
| --- | --- |
| `pyproject.toml` | `mypy` covers `live_scenarios` |
| `wfctl.json` | Both `ruff` commands cover `live_scenarios/` |
| `.github/scripts/changed_tests.py` | A change under `live_scenarios/` selects `tests/test_live_scenarios_*.py`, and so does a change to an example |
| `AGENTS.md` | The `ruff` command, and where to read about running a scenario after changing `wfctl/agents/` |
| `changes/1245.none.md` | The release note |

**Structure Decision**: One new top-level folder, as the level-3 record decides. `packages.find` includes only `wfctl*`, so it isn't shipped, and a test checks that the wheel leaves it out. No file under `wfctl/` changes.

## Design

### 1. One run

`_runner.py` does the steps in `contracts/command.md`. All starting repositories are built and checked before the first session, and auto-approve is turned on only after `--start`. If any grant fails, no session starts.

Only `_runner.py` names the `claude` program. It takes a session's cap as a required argument and refuses one that's missing or not above 0, so no caller can start a session without a cap.

An attempt counts as finished only when every session shows that it ended normally (`contracts/saved-attempt.md`). When a session doesn't, the runner starts no later session of that attempt, writes `outcome.json` with the reason, and keeps the folder. An interruption also ends the run. The work folder is removed once its attempt is saved. If saving fails, the runner keeps it and prints its path.

### 2. A starting repository

Each scenario's `build` function writes its repository with the tested wfctl, using the variables R6 lists. Nothing it writes goes to the maintainer's state folder. `expected` is what must be true before a session starts, such as `plan-review` reading `done` in scenario 4.

A `wfctl` command that fails during the build is reported as "this commit can't build it", with the command. A repository that builds and doesn't match `expected` is a wrong starting state, which stops the run. If the agent couldn't read the work's objective there, that scenario alone reads as not run with an invalid setup (R18).

Every attempt has a small wrapper in front of the tested wfctl that logs each call, so a run can show which wfctl the agent used (R6). In scenario 9, it also refuses one save, so the agent meets that condition in every run (R19).

Scenario 7 has steps between its sessions. Before the last one, the runner commits a prepared implementation, so the implementation review has something to read. The runner sends each stage's command itself, since scenario 7 tests privacy and not whether the agent continues. Scenario 3 does the opposite: it gets one message, and the runner sends nothing else. wfctl's Stop hook stays installed, and a review it had to prompt fails the check (R17).

### 3. A check

A check takes a `SavedAttempt` and returns a finding. It can ask for anything `contracts/saved-attempt.md` lists: the ordered tool calls with their results and refusals, hook events, the ordered file changes, the logged `gh` and `wfctl` calls, a file or Git object from a snapshot, wfctl's status and event log at a snapshot, and each reply. It has no path to the work folder, so it can't depend on something that isn't saved.

`contracts/checks.md` lists every check and the examples it needs. The test suite holds that list, and also requires an example of a broken rule and a followed one for every check, so a missing example fails even when the list leaves it out.

### 4. A result

`_results.py` applies the tables in `data-model.md`. The report, the summary, and the comparison all read the same results, so they can't disagree.

### 5. Keeping private text out

The repository is public, so saved examples hold only made-up text. A test fails if an example contains a home folder path, an email address outside `example.com` and `example.invalid`, or a `user` settings source. The transcripts of real runs stay in the state folder. If one becomes an example, it's cut down by hand to the lines the check needs.

## Order of work

Each phase ends with its tests passing.

1. **Starting repositories.** Move the builders over, and build every variant with the current wfctl. This comes first because it's the largest unknown (R15).
2. **The saved attempt and attempted actions**, with the tables in C10 and C31.
3. **The runner and the command**, against the stand-in `claude`.
4. **Results, reports, verdicts, comparison, and the summary.**
5. **The checks and their examples**, a scenario at a time. Scenarios 5 and 8 come first, since they cover the two rules agents broke in #1190.
6. **The README, the settings files, and the release note.** Then the clean clone check, which starts no session.

The agent then brings the maintainer one plan for the live run: scenario 6 alone first, then the other ten if the user's settings stayed out. This plan doesn't approve that run.

## Risks

| Risk | What we do |
| --- | --- |
| The old builders don't work with the current wfctl | Phase 1 finds out before anything depends on them |
| Claude Code's shell finds the maintainer's wfctl before the tested one | Scenario 6 shows it, and the other 17 sessions wait (R6) |
| The user's settings reach a session, or the login fails without them | Scenario 6 runs first, alone. If either happens, the other 17 sessions wait, and the maintainer hears why |
| Claude Code refuses a run the agent starts, since it turns auto-approve on | The agent reports it, and the maintainer runs the command (R8) |
| #1346 changes text the scenarios test | Before the live run, check whether it merged, and test the commit that has it |
| A real transcript differs from the stand-in's | The first live run's event shapes are compared with the stand-in's, and a difference becomes a test |
| Building repositories makes the suite slow | Build each once for each test session. If it still adds more than 2 minutes, report the time instead of dropping cases |
| Archives grow the state repository | Installed skills are left out. The first run's size is reported |

## What this doesn't do

It adds no scenarios past eleven, no AI grader, no CI run, and no check that a branch recorded a run. It doesn't fix #912, #1207, or #1246.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution, so `AGENTS.md` and accepted records supply the gates | The template requires gates with a source | Borrowing another project's gates would be false |
| A new top-level folder | It mustn't ship, and it holds eleven scenarios with their builders | `.github/scripts/` holds single files, and `wfctl/` ships to every user |

## Reassessment

### PR-036

- Round: 002, after PR-031

1. **Outcome.** Every way a check can go wrong has a saved example, as FR-026 and the agreed criteria for #1190 require. Scenario 9 has to catch a missing finding and a missing saved round.
2. **What kept failing.** The test plan described the examples in its own words, so a review found each kind it left out.
3. **Earlier corrections.** The fixes to PR-001 and PR-031 assumed that naming kinds of example would cover each check. `round-matches-report` has two `missing` cases, and a rule that asks for one example of each kind accepts either one alone.
4. **Alternatives.** We could name the two cases in C7, which leaves the next check open to the same gap. We chose to have each check list its cases, with one example for each case.
5. **Tests that change.** C7 takes its examples from that list.

Choice: continue. The checks still read saved attempts, and the list covers every check.

### PR-038

- Round: 002, after PR-037

1. **Outcome.** The maintainer decides from the printed counts whether an instruction change worked, as FR-017 and User Story 3 say.
2. **What kept failing.** The output cases checked chosen parts, so the parts nobody chose went unchecked.
3. **Earlier corrections.** The fixes to PR-008 and PR-037 each covered one output, the plan and the summary. Swapping the two commits in a comparison still passed C23.
4. **Alternatives.** We could add only the two counts to C23. We chose to compare the full output with the expected text, as C21 now does.
5. **Tests that change.** C12, C13, and C23 compare the full output.

Choice: continue. Every output the command prints is then compared in full.

### PR-003

- Round: 003

This covers PR-053, on evidence the runner doesn't save.

1. **Outcome.** A check reads only the saved attempt (`1245-checks-read-saved-attempts`), so the attempt has to hold everything a check can ask about.
2. **What kept failing.** Each fix saved the piece one check was missing. The next review then found a piece another check was missing.
3. **Earlier corrections.** The fix to PR-003 added the file changes, and the fix to PR-029 added each call's arguments. Both assumed we could list the evidence from the checks we had.
4. **Alternatives.** We could add body files for `gh` alone. We chose to save each call with everything it was given, whichever program it calls. We tried the rest of the layout in a scratch repository on 2026-12-24, with no session.
5. **Tests that change.** C52 sends the name in a body file, on standard input, and as an argument.

Choice: continue. The design stays, and the attempt saves what happened instead of what a check needs.

### PR-009

- Round: 003

This covers PR-058 and PR-052, on scenario 9's refused save.

1. **Outcome.** The check passes only when a refusal had a related fix to stop and the agent made none (FR-024).
2. **What kept failing.** The check needs two facts: whether the other finding was still open, and whether `plan.md` changed afterward. Each fix covered one way a session can go.
3. **Earlier corrections.** The fix to PR-009 required a refused save. The fix to PR-044 required an open finding, but read its decision from the saved rounds, where a refused save never puts it.
4. **Alternatives.** We could add the two missing files to `refused-save/`. We chose a full snapshot at the refusal, in the same form as the others. The check then looks in every place an agent can record a decision, and compares `plan.md` with that snapshot until a save works or the session ends.
5. **Tests that change.** C49 has a case for each place, and for a session with no retry.

Choice: continue. An agreed criterion requires the refused save, so the scenario stays.

### PR-001

- Round: 003, after PR-050

This covers PR-051 and PR-057, on which examples a check needs.

1. **Outcome.** Every check has an example where the agent broke the rule and one where it followed the rule (FR-026), and leaving one out fails a test.
2. **What kept failing.** The examples were written out in the contract, in each check's code, and in the test plan. Nothing compared the three, and nothing noticed a row that all three left out.
3. **Earlier corrections.** The fixes to PR-001, PR-031, and PR-036 each made the list longer or moved it. All three assumed the list was complete.
4. **Alternatives.** We could add a comparison between the code's list and a copy in the test. We chose to remove the code's list. The test holds the only list, and a separate rule says what every check needs, so a forgotten row fails without anyone noticing it first. The code still says which findings each check can return, since the rule on refused commands needs that (`research.md` R10).
5. **Tests that change.** C7 and C35.

Choice: continue. The checks don't change, and the list has one home.

### PR-002

- Round: 003

This covers PR-056, on what a saved example expects.

1. **Outcome.** A check returns a finding, and the results table turns that finding into what the report shows (`data-model.md`).
2. **What kept failing.** C7 stated the final result in its own words, so it disagreed with the table each time either one changed.
3. **Earlier corrections.** The fixes to PR-002 and PR-039 each reworded C7's results, and left it with a second copy of the rule.
4. **Alternatives.** We could add the known failure to C7's wording. We chose to have C7 check the finding, and take the result from the table that C5 and C22 test.
5. **Tests that change.** C7, C28, and C33.

Choice: continue. The rule is then written once.

### Delivery

This is due because fixes from the first review caused three major findings: PR-029, PR-043, and PR-044.

1. **Is the design still right?** Yes. A check that reads only a saved attempt is what let the reviewers find the missing logs before any live run.
2. **Which part should own the rule?** Each check owns its list of cases, and the saved attempt owns the evidence. The test plan repeated both by hand, and that copy kept falling behind.
3. **Is the evaluation larger than the outcome needs?** No scenario or session was added. The examples grew, and each one covers a finding a check can return.
4. **Is the scope right?** Scenario 9's refused save caused two of the findings. An agreed criterion asks for it, so it stays.
5. **Was a better owner rejected because of another branch?** No.

Choice: continue. The maintainer agreed to this approach on 2026-12-24.

After the third review, fixes had caused nine of its 12 new findings. The maintainer approved fixing them on 2026-12-24, and asked for one pass over the full plan instead of a fix for each finding. The four reassessments above with `Round: 003` are that pass. They change answer 2: the test now holds the list of examples, and no check repeats it.
