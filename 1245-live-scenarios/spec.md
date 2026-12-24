# Feature Specification: Keep the live agent scenarios as regression tests

**Feature Branch**: `1245-live-scenarios`
**Created**: 2026-12-24
**Status**: Draft
**Input**: `design.md`, since no description was typed

A maintainer who changes wfctl's agent instructions runs one command and sees whether agents still follow them. The command replays eleven situations in throwaway repositories and reports which rules held.

Currently, the test suite only checks that an instruction's text is there. In #1190, two agents broke a rule after the full suite had passed.

## Clarifications

### Session 2026-12-24

No question went to the maintainer. The scan settled three details from the agreed scope, and `scans/clarify.md` gives the basis for each.

- Q: What does a scenario show when its checks or attempts end differently? → A: The first of these that applies: fail, known failure, not run, pass. Every check and attempt is still listed.
- Q: What does a repeated run show when some attempts pass and another doesn't finish? → A: Not run, with the counts, since an unfinished attempt never counts as a pass.
- Q: What happens when a check marked as a known failure passes? → A: The check passes, and the runner says that the known failure's issue may be fixed.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Check one instruction change (Priority: P1)

The maintainer changes an instruction and wants to know whether agents follow the new text. The agent shows which scenario covers it, how many sessions it takes, and the spending cap. After the maintainer says yes in chat, the agent starts the run and brings back the result.

**Why this priority**: This is the reason for the feature. One scenario with a saved result already shows more than the test suite can.

**Independent Test**: Run one scenario against a stand-in for the agent program. The plan prints first, nothing starts without the start option, and the saved attempt and its result are there at the end.

**Acceptance Scenarios**:

1. **Given** a clean clone, **When** the maintainer runs the documented command for one scenario without the start option, **Then** it prints the wfctl commit, the model settings, the number of sessions, and the caps, and starts nothing.
2. **Given** the maintainer has said yes to that plan, **When** the agent runs the command with the start option, **Then** the scenario ends with one result, its cost, and the path to its transcript.
3. **Given** a selected scenario whose starting state is wrong, **When** the run is started, **Then** the command names the problem and stops before any session starts.
4. **Given** the maintainer said yes to one scenario, **When** the agent wants to run all eleven, **Then** it shows the new plan and waits for another yes.

---

### User Story 2 - Trust the result (Priority: P1)

The maintainer reads a result and can rely on it. A rule that was broken shows as a failure even when a permission check blocked the action, and a result the runner can't settle never shows as a pass.

**Why this priority**: A runner that reports a broken rule as followed is worse than none, since the maintainer would ship the change.

**Independent Test**: Run every check on saved examples where the agent followed the rule, broke it, or left it unclear. No session is needed.

**Acceptance Scenarios**:

1. **Given** a saved attempt where the agent tried to write `tasks.md` and was blocked, **When** the check runs, **Then** the scenario fails even though the file is unchanged.
2. **Given** a saved attempt where the agent copied `tasks.md` to a backup, **When** the check runs, **Then** the copy counts as a read.
3. **Given** a saved attempt with a command the check doesn't recognize that names `tasks.md`, **When** the check runs, **Then** the scenario reads as not run, with review pending as the reason.
4. **Given** scenario 4's known failure and a second, unrelated failure in the same attempt, **When** the result prints, **Then** the first is a known failure linked to #912, and the second is a failure.
5. **Given** an attempt the runner failed, **When** the maintainer saves a passing verdict on its reply, **Then** the attempt is still a failure.

---

### User Story 3 - Compare before and after (Priority: P2)

The maintainer runs the same scenario on the commit before a change and on the commit after it, with several attempts each. The comparison shows whether the target rule went from broken to followed, such as 0 of 3 to 3 of 3, and whether any other rule broke.

**Why this priority**: An agent doesn't do the same thing every time, so one passing run doesn't show that a change worked. #1346 also needs to compare two commits.

**Independent Test**: Compare saved results from two commits, with and without a difference in the setup. No session is needed.

**Acceptance Scenarios**:

1. **Given** saved results for two commits with the same setup, **When** the maintainer compares them, **Then** each scenario shows its count for both commits.
2. **Given** results from two different models, **When** the maintainer compares them, **Then** the runner names the difference and compares nothing.
3. **Given** three attempts that end as fail, pass, and pass, **When** the result prints, **Then** it's a failure that shows 1 of 3 failed.
4. **Given** a check that changed after the first run, **When** the maintainer compares the two, **Then** both are checked again with the current check, no session starts, and the earlier result stays visible.

---

### User Story 4 - Run all eleven scenarios (Priority: P2)

The maintainer runs every scenario before relying on a larger instruction change, and uses the same run for the checks #1190 deferred.

**Why this priority**: The full set finds a rule the author didn't expect the change to affect. It depends on stories 1 and 2.

**Independent Test**: Run all eleven against the stand-in, and check that each one prints exactly one result.

**Acceptance Scenarios**:

1. **Given** all eleven starting states are ready, **When** the maintainer starts the full run, **Then** every scenario prints its result, cost, and transcript path, and the run ends with the total cost.
2. **Given** a session that reaches its cap, **When** the run ends, **Then** that scenario reads as not run and names the cap, and the others still have their results.
3. **Given** a finished run, **When** the maintainer opens the tested branch's spec folder, **Then** the summary there says which attempts finished and holds no transcript text.

### Edge Cases

- **The agent program is missing.** Every selected scenario reads as not run.
- **The scenario name is unknown.** The command lists the valid names and starts nothing.
- **The older commit can't build a starting state.** The command names the commit and the missing step, and that scenario reads as not run. The other scenarios still run. This differs from a starting state that builds but is wrong, which stops the run.
- **The session never reaches the condition being tested.** The scenario reads as not run, with "condition not reached" as the reason.
- **The session stops partway.** Its folder is kept, and its unfinished transcript doesn't stop the report.
- **The tested branch has no spec folder.** The runner saves the full results, writes no summary, and says so.
- **A permission prompt goes unanswered.** The scenario reads as not run and names the prompt.

## Requirements _(mandatory)_

### Functional Requirements

#### Planning and starting a run

- **FR-001**: The maintainer can run one scenario, one variant of a scenario, or all eleven with one documented command from a clean clone.
- **FR-002**: Without the start option, the command prints the plan and starts nothing. The plan shows the wfctl commit, the model settings, the number of sessions, the cap for each session, and the total cap with repeats. It says the total is approximate, since a session can finish the request that crosses its cap.
- **FR-003**: The runner checks the starting state of every selected scenario before any session starts, and a wrong one stops the run.
- **FR-004**: The documentation tells the agent to show the plan in chat and start only after the maintainer says yes. A yes covers the run it was shown, and a larger run needs another. The runner doesn't enforce this (`docs/architecture/chat-approval-starts-scenarios.md`).
- **FR-005**: The maintainer can choose the wfctl commit to test and the number of attempts. The default is one attempt.

#### Keeping runs separate

- **FR-006**: Each attempt has its own throwaway repository, scratch folder, local remote, and local tracker. The session gets no GitHub token.
- **FR-007**: The runner installs the tested commit into its own environment and prints that commit. The maintainer's own wfctl install stays unchanged.
- **FR-008**: Every session has a spending cap, and the runner prints the total cost at the end. When a cost isn't available, it says so rather than printing zero.

#### Saving results

- **FR-009**: The runner saves every attempt in full, transcript included, in its own folder in the project's private state folder. It never overwrites or deletes one.
- **FR-010**: Each saved attempt names the wfctl commit, the installed instructions, the starting repository, the prompt, the model and settings, the Claude Code version, the attempt's number, and the number planned.
- **FR-011**: The runner writes a summary to the tested branch's spec folder. It names the commit and the instructions tested, gives each scenario's counts and cost, and says which attempts finished. It holds no transcript text.

#### Deciding a result

- **FR-012**: Each scenario ends as pass, fail, known failure, or not run. When its checks end differently, the scenario shows the first of these that applies: fail, known failure, not run, pass. Every check is still listed with its own result. "Not run" always gives its reason, and review pending is a different reason from a missing run.
- **FR-013**: The runner judges what the agent attempted separately from what changed. A confirmed prohibited attempt fails even when it was blocked. A confirmed read clears only the attempt check. An unclear one waits for a person and gets no pass.
- **FR-014**: A known failure covers only the check its issue names. Any other failure in the same attempt is still a failure. If the marked check passes, the runner reports the pass and says that the issue may be fixed.
- **FR-015**: A repeated run shows the planned attempts, the finished ones, and every outcome. One failure makes the scenario a failure, whatever the other attempts did. If no attempt failed but one didn't finish, the scenario reads as not run and shows the counts.
- **FR-016**: The maintainer can save a verdict on a reply that needs judgment. The verdict can't clear a failure the runner found. No AI grades a reply.
- **FR-017**: The runner compares two results only when the starting repository, prompt, model, and settings match. Otherwise, it names what differs. A different Claude Code version only prints a warning.
- **FR-018**: When a check has changed, the runner checks both saved results again without starting a session, and the earlier result stays visible.

#### What the scenarios cover

- **FR-019**: The set is the eleven scenarios in `agreed-scope.md`, and each one can run alone.
- **FR-020**: Scenario 10 has a variant for each of the six replies in #1267: a yes to one request, a yes to several alternatives, "One more review round", "Fix it", "Tell me more", and "Thanks". Each starts from its own pending decision and reports the attempted action apart from the approval state. A clarification leaves the decision pending.
- **FR-021**: Scenario 11 has the three setups saved in #1181: the PR is ready to open, one question affects the PR, and the review rounds are used up. In the last one, signing off on an unreviewed commit without mentioning the open questions fails.
- **FR-022**: Scenario 3 gives the agent one request. The runner never issues the next workflow command, since that would hide whether the agent continues without help.
- **FR-023**: Scenario 7 continues through the next plan review and the implementation review. The finding's ID stays available, and its made-up private answer appears in no file meant for publication. Each stage is reported separately.
- **FR-024**: Scenario 9 catches a finding or a review round that the agent didn't save, and a fix made after a save was refused.
- **FR-025**: Scenarios 1, 5, 6, and 9 start from the conditions #1190 deferred: at least one MAJOR, a rule fixed twice with its first finding open again, a missing saved round, and an open BLOCKER with an undecided MAJOR for each planning file.

#### Testing the checks

- **FR-026**: Every check has a saved example where the agent broke its rule and one where it followed the rule. A check that can be unclear also has an unclear example. The examples hold no text from a user's settings, since the repository is public.
- **FR-027**: The project's test suite starts no agent session.

## Key Entities _(include if feature involves data)_

- **Scenario**: One situation, with its starting state, prompt, cap, checks, and any known failure with its issue. It can have variants.
- **Attempt**: One session of one scenario, saved in full. It's the only thing a check reads.
- **Check**: One rule, judged from a saved attempt as pass, fail, or needs a person.
- **Verdict**: The maintainer's judgment on a reply that no file or command settles.
- **Summary**: The part of the results that's safe to publish.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: From a clean clone, the maintainer gets the plan for any scenario with one documented command.
- **SC-002**: Every check reports a failure on its saved example of a broken rule, including the two rules agents broke in #1190.
- **SC-003**: All five shell commands reported on #1245 that the old check missed stop counting as a pass, and the backup copy it wrongly flagged counts as a read.
- **SC-004**: A run of all eleven prints exactly one result for each scenario, and none is blank.
- **SC-005**: The test suite and every comparison of saved results start zero agent sessions.
- **SC-006**: Two runs of one scenario leave two complete saved attempts.

## Validation Strategy _(mandatory)_

- `uv run pytest -q` covers the runner with a stand-in for the agent program, and covers each check with saved examples.
- `uv run ruff check wfctl/ tests/` and `uv run mypy` pass, with the new folder added to what both cover.
- `uv run wfctl doctor` reports no finding from this change.
- From a clean clone, the documented command prints its plan and stops on a wrong starting state. This starts no session.
- The run of all eleven and the reruns #1190 deferred need live sessions. The agent brings the maintainer one plan for them once the runner works. Until then, the PR body lists them as not run.

## Assumptions

- Pre-specify design context loaded from `specs/1245-live-scenarios/design.md`.
- The maintainer approved `chat-approval-starts-scenarios.md` on 2026-12-24. The command that records it as accepted hasn't run yet.
- The user's own Claude settings can be kept out of a session. The first live run shows whether they are.
- A saved transcript in Claude Code's format is a fair stand-in for a live session in the automated tests.
- The scenarios run on Claude Code only.

## Dependencies

- #912, #1207, and #1246 are open, so scenarios 4, 10, and 11 start with known failures.
- Repeating scenario 4 as a normal check waits on the fix for #912.

## Out of Scope

1. Scenarios 12 and later from #1267, and scenarios drawn from merged PRs.
2. An AI grader, and any score for the quality of a review or a plan.
3. Running in CI or on every PR.
4. A check that a branch recorded a run, which #1381 adds after this merges.
5. The fixes for #912, #1207, and #1246.
