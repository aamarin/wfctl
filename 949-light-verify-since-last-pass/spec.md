# Feature Specification: A light verify picks tests from changes since its last pass

**Feature Branch**: `949-light-verify-since-last-pass`
**Created**: 2026-12-26
**Status**: Draft. Asking only before large runs is the candidate design, and it's unproven (maintainer, 2026-12-27). Implementation is deferred until #1402 has merged and the questions in `trial-method.md` are answered
**Input**: Issue #949, as saved in `agreed-scope.md`, and the maintainer's decisions of 2026-12-26

After a small fix on a long branch, a light run repeats the tests for every file the branch has ever changed. On large runs, this feature measures from the last passing run instead. The agent that made the change can add tests it thinks are at risk, and a test file that failed on the branch keeps running. Smaller runs keep the selection they have after #1402, because asking the agent would take longer than the tests it avoids.

The full `wfctl verify` before a PR doesn't change. It still runs every test, and it's the only check that covers what a light run leaves out.

## Terms

- **Light run**: one `wfctl verify --light` in this repository.
- **Existing selection**: the test files `changed_tests.py` selects by name for everything changed since `main`, as #1402 leaves it, before this feature adds or removes any.
- **Large run**: a light run whose existing selection has 20 or more test files, or is the whole suite. Any other light run is a **smaller run**.
- **Counted pass**: a `wfctl verify`, light or full, that passed on a clean tree that didn't change while it ran, at an ancestor of HEAD, with the command list `wfctl.json` declares for that kind today.
- **Starting point**: the latest counted pass, or where the branch left `main` when there is none.
- **Declaration**: the agent's saved list of extra test files for everything changed since the starting point, or `none`.
- **Wider run**: a large run that also selects the tests for every file the branch changed since `main`.
- **Finished run**: a light run whose tests ran to the end and whose result was saved.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A small fix gets a small light run (Priority: P1)

An agent fixes one review finding on a branch that has changed many files. When the light run would be large, it tests that fix, not the branch's whole history.

**Why this priority**: This is what issue #949 asks for, and all of the time savings come from it.

**Independent Test**: Pass a light run, change one module, and check which tests the next run selects.

**Acceptance Scenarios**:

1. **Given** a counted pass and a large run, **When** the agent changes one module and declares `none`, **Then** the light run selects only that module's tests and any kept failures.
2. **Given** a counted pass and a large run, **When** the branch merges `main`, **Then** the light run also selects the tests for the files the merge brought in.
3. **Given** a rebase that drops the passing commit, **When** the next light run starts, **Then** it measures from an older counted pass, or from `main`.
4. **Given** an existing selection of 19 test files, **When** a light run starts, **Then** it runs the existing selection the way #1402 does, asks for no declaration, and measures nothing from the last pass.

---

### User Story 2 - A known failure keeps running (Priority: P1)

A test file fails in a light run, and the change that would select it is later reverted, stashed, or squashed. The file still runs in every later light run on the branch.

**Why this priority**: Measuring from the last pass selects fewer tests, and the maintainer requires that this never hides a failure the branch has already seen.

**Independent Test**: Fail a test, remove the change that selected it, pass a run, and check that the file is still selected.

**Acceptance Scenarios**:

1. **Given** a finished run in which a test file failed, **When** any later light run starts, **Then** it selects that file, whatever passed in between.
2. **Given** a run that was killed partway, **When** the next light run starts, **Then** it repeats every file the killed run had selected.
3. **Given** a smaller run and a test file that failed earlier on the branch, **When** the light run starts, **Then** it runs its existing selection and that file, and asks for no declaration.

---

### User Story 3 - The agent adds tests, and its declaration covers every change (Priority: P1)

The agent knows a fix could break a test that no file name points to. It declares that test, and the light run includes it.

**Why this priority**: File names alone caught 2 of 4 broken fixes in the experiment, while today's selection catches 3. The agent's tests close that gap.

**Independent Test**: Declare a test that no changed file selects and check that it runs. Then add a commit and check that the old declaration no longer counts.

**Acceptance Scenarios**:

1. **Given** a change since the starting point, **When** the agent saves a declaration, **Then** it's first shown every file changed since the starting point and the tests already selected.
2. **Given** a code commit with no declaration followed by a documentation commit, **When** the agent declares `none`, **Then** the declaration covers both commits, because both are in the list it was shown.
3. **Given** a saved declaration, **When** the agent commits, amends, or cherry-picks something that changes the code, **Then** the declaration no longer counts, and the next large run is wider.
4. **Given** no declaration, **When** a person or an agent starts a large run, **Then** the run is wider and prints the command that saves a declaration.

---

### User Story 4 - Missing evidence runs more tests, not fewer (Priority: P2)

The saved record of earlier runs is damaged or incomplete. The light run says so and runs the whole suite.

**Why this priority**: It protects Story 2 in cases that should be rare.

**Independent Test**: Damage one line of the event log after a failed run and check that the next run is the whole suite.

**Acceptance Scenarios**:

1. **Given** a run in which three test files failed, **When** its saved result can't be read in full, **Then** none of it is used, and the next light run is the whole suite.
2. **Given** a whole-suite light run after damage, **When** it finishes, **Then** the files it found failing are kept, and later runs are small again.

---

### User Story 5 - The maintainer can tell whether this pays off (Priority: P2)

The maintainer sees estimated savings, known missed failures, and what the agents' part cost before most of the code is written, and measured ones before any PR.

**Why this priority**: The estimated savings depend on how often agents save a declaration and how often runs are large. Nobody has observed the first, and the second is changing.

**Independent Test**: Read the trial's report and check that it separates what was observed from what was assumed.

**Acceptance Scenarios**:

1. **Given** the combined outcome in SC-001 isn't "proceed", or the maintainer hasn't approved the code, **When** the agent would start the code, **Then** it stops and asks the maintainer.
2. **Given** finished code, **When** the benchmark misses a threshold, **Then** no PR step runs until the maintainer decides.

### Edge Cases

| What happens | Result |
| --- | --- |
| A commit is amended or squashed and the code stays the same | The declaration still counts, because it's tied to the code and not to the commit |
| A commit is amended or squashed and the code changes | The declaration doesn't count, so the run is wider |
| A cherry-picked commit carries a message written elsewhere | Commit messages aren't read, so it has no effect |
| The branch is rebased | Passes from before the rebase stop counting, and so do their declarations |
| The tree has uncommitted edits | The edits are tested, no declaration can cover them, and the run is wider |
| Nothing changed since the starting point | No declaration is needed. A large run selects only the kept failures |
| A branch's existing selection grows from 19 to 20 test files | Runs from then on are large, and measure from the latest counted pass, including one from a smaller run |
| A declaration is saved and the next run is a smaller run | The run ignores it and keeps its existing selection |
| A smaller run has 19 selected files and 3 kept failures | It runs all 22 and stays a smaller run, so nobody is asked |
| A smaller run has 1 selected file and 1 kept failure | It runs both on four workers, since #1402's rule for workers counts the files that run |
| A smaller run recovers with the whole suite | It stays a smaller run, so nobody is asked |
| A declared or failed test file is deleted | It's skipped and its name is printed. It runs again if the file comes back |
| Two runs overlap because the worktree couldn't be locked | Each run saves its own result, and the failures of both are kept |
| The branch is renamed, so its log starts empty | The failures saved under the old name still run. If that log can't be read, the next light run is the whole suite |
| The branch's state folder is deleted | See "What isn't guaranteed" |

## Requirements _(mandatory)_

### Functional Requirements

**What a light run selects**

- **FR-001**: A large run MUST select the tests for every file changed since the starting point, including uncommitted and new files.
- **FR-002**: Files brought in by a merge from `main` MUST count as changed.
- **FR-003**: A changed helper under `tests/` MUST select the test files that import it, directly or through another helper.
- **FR-004**: A changed module under `wfctl/` or a changed architecture view MUST select the test that compares the two. It caused 7 of the 15 full-run failures found where a light run had passed.
- **FR-005**: A change to the selection script since the starting point MUST select the whole suite.
- **FR-021**: A smaller run MUST keep its existing selection and run it the way #1402 does. It MUST NOT measure from the starting point, ask for a declaration, or use one. There is one exception, which the maintainer approved on 2026-12-27. FR-012 to FR-016 apply to smaller runs too, so a smaller run also repeats test files that failed earlier on the branch, and recovers the same way after a killed run or records that can't be trusted. SC-004 takes precedence over keeping smaller runs identical to #1402. None of this asks the agent for anything.
- **FR-022**: Whether a run is large MUST be decided from the existing selection, before this feature adds or removes a test. A kept failure, a repeated selection, or a whole-suite recovery MUST NOT make a run large, and MUST NOT lead to a request for a declaration. The limit is 20 test files. It's fixed before the new runs in `trial-method.md` are evaluated, and it isn't adjusted on them.
- **FR-024**: Agents MUST be told to declare only when the latest light run on their branch reported that it was large. An earlier large run doesn't count once a smaller run has followed it. A command before every run would take more time than it saves on smaller runs. A large run that follows a smaller run, or that is the branch's first, then has no declaration and is a wider run. When a smaller run follows a large one, the agent runs the command once and is told that no declaration is needed.
- **FR-023**: FR-002 to FR-005 apply to large runs. A smaller run follows whatever rules the existing selection has.

**What the agent declares**

- **FR-006**: An agent or a person MUST be able to save a declaration with one command, naming test files or `none`. The command MUST print every file changed since the starting point and the tests already selected. When the next run would be a smaller run, it MUST say that no declaration is needed and save nothing.
- **FR-007**: A declaration MUST record the starting point and the exact code it was made for. It counts only while both still match.
- **FR-008**: The command MUST refuse, and save nothing, when a name isn't a test file in the current commit, when `none` comes with a name, or when the tree has uncommitted edits.
- **FR-009**: When something changed since the starting point and no declaration counts, a large run MUST be a wider run and MUST print the command that saves one.
- **FR-010**: Every file named in any declaration since the starting point MUST be selected by a large run, even after a newer declaration replaces it.
- **FR-011**: A declaration MUST only add tests. It can't remove one that another requirement selects.

**What is kept after a failure**

- **FR-012**: A light run MUST save which test files it selected before the first test starts, and which files failed when it ends.
- **FR-013**: A test file that a finished run saved as failing MUST be selected by every later light run on the branch, including a failure saved under a name the branch had earlier.
- **FR-014**: When a run saved its selection and didn't finish, later light runs MUST repeat that whole selection until one of them finishes with all of it. Any failure that run did save is kept as FR-013 says.
- **FR-015**: A light run MUST be the whole suite when its records can't be trusted, and stay so until a whole-suite light run finishes or a full `wfctl verify` counts as a pass. The records can't be trusted when:
  1. A line in the event log can't be read, or one of this feature's lines has a missing or malformed field.
  2. wfctl logged a failed light run whose tests failed, and no finished run names a failing file for it.
  3. The log is missing, or holds no light run, although `verify-light.json` or a branch rename shows there was one, or the log under the branch's earlier name can't be read.
- **FR-016**: If the selection can't be saved, the run MUST stop before any test. If the result can't be saved, the run MUST print the failing files and exit with an error.

**What it prints and leaves alone**

- **FR-017**: A light run MUST print whether it's large or smaller, and how many test files it repeats because of earlier failures or a recovery. A large run MUST also print its starting point and why, and how many test files came from the changes, the declarations, earlier failures, and a wider run.
- **FR-018**: `--dry-run` and `--base` MUST save nothing.
- **FR-019**: The full `wfctl verify` MUST still run every test and never use the selection script.
- **FR-020**: The feature MUST NOT start an AI call, change anything under `wfctl/`, or depend on one agent host. The `wfctl/` part is open: the maintainer prefers that wfctl stores the declaration, and `managed-selection.md` evaluates that.

## What's guaranteed, and what isn't

Keeping a failure is only as good as the record of it, so the promise has conditions.

**Guaranteed.** While the branch's event log is present and readable, a test file that a finished light run saved as failing runs in every later light run. One line holds all the failing files of a run. If three files failed, the line names all three or can't be read, so two of three can't survive as a normal-looking result.

**Handled by running more.** A killed run repeats its selection. Damaged, missing, or contradictory records run the whole suite. The lines that can still be read keep counting, and whatever fails in that run is kept too.

**What isn't guaranteed:**

1. A failure whose name was never saved, and that doesn't fail in the repeated run, is forgotten. This can happen when the change that caused it was stashed or reset first.
2. A failure saved in a line that was later damaged is forgotten if it doesn't fail in the whole-suite run that follows. This is the one case where a saved failure doesn't last for the branch's lifetime while the log exists.
3. If someone deletes the branch's whole state folder, or continues the branch on another machine, nothing shows there were earlier runs. The light run measures from `main` and says it found none.
4. If every line about a run is removed by hand and the rest of the log stays valid, nothing shows the gap.
5. A failure seen outside a light run, including in a full `wfctl verify`, isn't kept.
6. A declaration shows which changes the agent was shown. It doesn't show that the agent thought about them.

The full `wfctl verify` before the PR runs every test, so it covers all six for any failure still in the code.

## Key Entities

- **Declaration**: the starting commit, the code it covers, and the named test files. Saved in the branch's event log.
- **Run start**: a run's id, commit, and selected test files.
- **Run result**: the same id, how the tests ended, and every test file that failed.

All three are new lines in the event log wfctl already keeps for the branch. They're never edited, and they go away with the branch's state folder.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Before most of the code is written, the five questions in `trial-method.md` are answered separately, and the combined outcome is "proceed": participation, selection quality, overhead, net time, and economic value. That file holds the definitions, limits, and sample sizes for this spec and the trial's.
  1. **Participation** decides whether the mechanism is operationally practical. It comes from the live trial.
  2. **Net time and economic value** decide whether it's worthwhile. They come from runs logged after #1402 merges, never from the past runs that produced the design.
  3. **Quality** counts as preserved only when there's enough evidence to show it. Too few failures to tell is "inconclusive", which keeps the combined outcome from being "proceed". The trial doesn't establish quality.
  4. **Proceed** returns the feature to the maintainer for an implementation decision. **Stop** means we recommend not building it in this form. **Inconclusive** returns the expected value and the cost of more evidence. None of them approves code, spending, or an extension.
  5. The net-time and economic questions are checked first, with assumptions that favor the feature. If it fails even then, we recommend stopping without a live trial.
  6. The $5 budget doesn't set any limit or sample size.
  7. The first check also answers the four questions under "Questions for the first evaluation" in `trial-method.md`, and it counts the time that kept failures and recoveries add. It reports the feature's benefit separately for each level of concurrency, using #1402's final measurements, since one average doesn't apply to every workload.
  8. None of this replaces or lowers SC-002 through SC-009. The finished code still needs actual before-and-after measurements under representative concurrent workloads.
- **SC-002**: Across all replayed runs, total light-run time with four workers and this feature is at least 40% lower than with today's script, the one on `main` at bcf5da09.
- **SC-003**: Across the better-logged runs, total light-run time with both is at least 20% lower than with today's script.
- **SC-004**: No benchmark run drops a failure that an earlier finished run saved.
- **SC-005**: The new selection misses no more failures, and passes wrongly no more often, than the script it replaces. Every miss is listed with the number it's out of.
- **SC-006**: The benchmark reports total time, median, and 95th percentile for all three scripts, and keeps observed participation apart from assumed participation.
- **SC-007**: The time and tokens agents spend on declarations are reported beside the test time saved.
- **SC-008**: After ten branches, total cost for each branch is compared with earlier branches: agent time and tokens, light runs, full runs, and review rounds.

- **SC-009**: The benchmark reports three comparisons under the same conditions: today's script against four workers, four workers against four workers with this feature, and today's script against both. Each one is reported for each representative level of concurrency, meaning the number of worktrees testing at once. The second one is this feature's own benefit, and it's reported with its cost, since four workers alone may already meet SC-003.

If SC-002, SC-003, SC-004, or SC-005 isn't met, or the low end of the 90% range across branches is below zero, the work stops for the maintainer before any PR step.

## Validation Strategy _(mandatory)_

- `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy` pass.
- Integration tests run `wfctl verify --light` in a scratch repository for each scenario and edge case above. `test-plan.md` lists them.
- The benchmark in the design record compares the old and new scripts on the same commits before any PR step.
- A full `wfctl verify` passes before the PR.

## Out of Scope

- Shipping this in wfctl for other repositories.
- Teaching agents how to find affected tests, or judging whether expected behavior is right.
- A general way for a test file to declare the repository files it reads. FR-004 covers the one test the evidence supports.
- The five possible bugs in `unconfirmed-findings.md`.
- Running long light runs on four workers. #1402 does that first, as its own change.
- Measuring from the last pass on smaller runs.

## Assumptions

- Large runs stay common enough to matter. They were 23% of past light runs, but only 10 of the 107 since 2026-12-20, which would cut the average saving from 52 s to 11 s. At the pace of those runs, that doesn't pay back the work within 90 days.
- Pre-specify design context loaded from `design.md` and the design record it names.
- Agents load `AGENTS.md` in Claude Code, Codex, and Bob Shell. Bob Shell's part comes from IBM's documentation and wasn't tried.
- An agent can run the declaration command without a new permission. If a host asks each time, participation will be lower, and the trial will show it.
