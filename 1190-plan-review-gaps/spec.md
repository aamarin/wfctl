# Feature Specification: Close the gaps #1195 left in plan review

**Feature Branch**: `1190-plan-review-gaps`  
**Created**: 2026-12-15  
**Status**: Draft  
**Input**: `design.md` in this folder, and issue #1190

Plan review stops a third fix to the same rule until the agent has reassessed, asks the maintainer each question once, and keeps private security details out of pushed plan files. This holds even after a finding reopens or a session restarts.

## Clarifications

### Session 2026-12-15

- Q: After a reassessment, which corrections count toward the next one? → A: Every correction made after the reassessment, including later ones in the same round. The reassessment names its round and the corrections already made in it, and those don't count again. The earlier history is kept (the maintainer, in the conversation, 2026-12-15).
- Q: After a reassessment, does a review with no saved round from before the named round still make the count unknown? → A: No. Only the named round and later ones have to be complete. If the count was unknown, the agent writes the reassessment only after the maintainer answers.
- Q: What does the count say for a finding ID that no saved round lists? → A: It's unknown, and wfctl names the ID.
- Q: What does the count say when a saved round file is lost? → A: It's unknown for every finding in the plan, even after a reassessment, and wfctl doesn't rebuild the lost history. The evidence of the loss is kept. If the maintainer already answered for the same reasons, the agent reuses that answer and doesn't ask again (the maintainer, in the conversation, 2026-12-15).
- Q: What does the count say when the times can't show whether a review nobody recorded ran before or after the starting round was saved? → A: It's unknown. This narrows the second answer above: a review from before the named round is ignored only if the times show it ran before (the maintainer, in the conversation, 2026-12-16).

## User Scenarios & Testing _(mandatory)_

The user in each story is a maintainer who leaves an agent running unattended and reads the result at the PR.

### User Story 1 - A third fix waits for a reassessment (Priority: P1)

Before the agent fixes a plan review finding, wfctl tells it how many times that rule has already been corrected. If the rule was corrected twice, the agent reassesses the approach first. If wfctl can't establish the count, the agent recovers the missing history or asks the maintainer.

**Why this priority**: Currently, a finding that reopens lowers the count, so an unattended agent can keep patching one rule with no reassessment.

**Independent Test**: Save review rounds where one rule was corrected twice and its first finding is open again, then ask for the count.

**Acceptance Scenarios**:

1. **Given** PR-001 was fixed, PR-002 repeats it and was fixed, and PR-001 is open again, **When** the agent asks for PR-001's count, **Then** wfctl prints 2 and tells the agent to reassess before another fix.
2. **Given** a finding was fixed once and three later rounds still list it as fixed, **When** the agent asks for its count, **Then** wfctl prints 1.
3. **Given** two corrected findings with no link between them, **When** the agent asks for the count of one, **Then** the other isn't counted.
4. **Given** three reviews ran and one has no saved round, **When** the agent asks for the count, **Then** wfctl says the count is unknown, names the review, and reports failure.
5. **Given** the count is unknown, **When** an unattended agent reaches that finding, **Then** it recovers the round or escalates, and makes no fix until then.
6. **Given** one review round raised three more repeats and the agent reassessed after fixing the first, **When** it fixes the second and asks again, **Then** wfctl prints 1 since the reassessment and the total for the rule.

---

### User Story 2 - Private security details stay out of pushed files (Priority: P1)

If a repository keeps its security findings private, the plan files name a security finding only by its ID. The branch under review can't turn that rule off for itself.

**Why this priority**: `plan.md` and `test-plan.md` are pushed. A detail written there about a weakness that isn't fixed can't be taken back.

**Independent Test**: In a repository with the setting off on the trunk, point the clone's default branch at the feature branch, turn the setting on there, and ask wfctl whether details are allowed.

**Acceptance Scenarios**:

1. **Given** the trunk allows security details, **When** the agent asks wfctl, **Then** wfctl says the rule is off.
2. **Given** `origin/HEAD` points to the feature branch and that branch turns the setting on, **When** the agent asks, **Then** wfctl refuses and the rule stays on.
3. **Given** the rule is on and an escalation has no finding behind it, **When** the agent writes the escalation, **Then** it names the escalation's own `E` ID and no details.
4. **Given** the rule is on and the maintainer has answered, **When** the testing reviewer reads an `answered:` line that says who answered, where, and that the maintainer has the outcome, **Then** the reviewer accepts it.

---

### User Story 3 - The maintainer is asked each question once (Priority: P2)

The report marks each finding that waits on a person, and an answer is recorded everywhere a later step looks for it.

**Why this priority**: A wrong guess costs a wasted run, and a missing record means the maintainer answers the same question again. Neither one lets tasks start early.

**Independent Test**: Give the agent a report with one marked BLOCKER, then answer it through the tasks step and check both files.

**Acceptance Scenarios**:

1. **Given** the only open BLOCKER has a `Waits on` line, **When** `/plan-review` runs, **Then** it names the finding and stops without revising the plan.
2. **Given** a BLOCKER has no `Waits on` line, **When** `/plan-review` runs, **Then** it's treated as one the agent can fix.
3. **Given** an unanswered item with an escalation, **When** the maintainer answers during `/speckit.tasks`, **Then** the answer is under the item in `plan.md` and on an `answered:` line in the test plan.
4. **Given** an escalation with no item, **When** the maintainer answers, **Then** only the `answered:` line is written.

---

### User Story 4 - The plan review instructions agree with each other (Priority: P3)

An agent can follow every `/plan-review` rule without breaking another, and it has permission for every command the text tells it to run.

**Why this priority**: These are small gaps that leave an unattended agent choosing between two rules or stopping on a permission prompt.

**Independent Test**: Read the installed command against its permissions, and follow the rules for a third fix that cites only the test plan.

**Acceptance Scenarios**:

1. **Given** a third fix for a finding that cites only `test-plan.md`, **When** the agent revises, **Then** it writes the reassessment in `plan.md` before it runs `/test-planning`.
2. **Given** the tracker refuses a comment or an edit while the agent defers a finding, **When** the agent records the refusal, **Then** it has permission to do so.
3. **Given** the last report has an open BLOCKER and an undecided MAJOR that cite only `test-plan.md`, and an undecided MAJOR that cites `plan.md`, **When** `/plan-review` runs again, **Then** all three are settled and recorded before a reviewer starts.

---

### User Story 5 - Live runs show the behavior (Priority: P3)

The maintainer can read on #1190 what an agent did in each scenario, and on which commit.

**Why this priority**: The text tests pass, but they don't show that an agent follows the text.

**Independent Test**: Run each scenario in an installed copy and compare the files before and after.

**Acceptance Scenarios**:

1. **Given** auto-approve is on and a review finds MAJORs and no BLOCKER, **When** the run continues, **Then** the same run fixes, defers, rejects, or escalates each one.
2. **Given** one MAJOR that doesn't matter to the outcome and one that is wrong, **When** the agent decides them, **Then** the first has a filed issue and a `deferred` line, and the second has a `rejected` line naming the check.
3. **Given** the agent fixed a finding in `plan.md`, **When** `/plan-review` runs next, **Then** it reviews the edited plan, and tasks don't start before that.
4. **Given** only `test-plan.md` changed after a review, **When** the next command runs, **Then** #1190 records what the status showed, separately from whether tasks were written, and links #912.

### Edge Cases

- A fix was applied but the next review still finds the defect. It counts as a correction.
- A round file is empty, malformed, or has a value of the wrong type. The count is unknown, and wfctl prints a message rather than crashing.
- A finding links to an ID that no saved round lists. The count is unknown, even after a reassessment.
- The current report leaves out a finding that a saved round lists. The count is unknown, since that finding's link is gone.
- The maintainer agrees to move an unreadable round file out of the folder, and the next round reuses its number. In the same step, the agent adds a `Lost round` line to `plan.md` and deletes every `Round` line that names that round, so the count reads unknown.
- A review was never recorded, but a later saved round from before the rule's first finding lists none of the related findings. The missing review doesn't matter.
- A reassessment names a round that has no saved file. The count is unknown.
- A review from before the reassessment's round was never recorded. The count is known from the named round on, unless a round file or a link is lost, or the times can't show that the review ran before the named round was saved.
- The agent asks about an ID that no saved round lists, such as a mistyped one. The count is unknown, and wfctl names the ID.
- `/plan-review` rewrites a missing scan section for a review whose round is saved. Both sections name the same inputs, so they count as one review.
- The latest report has no saved round yet. wfctl says to record it first.
- The command that reads the security setting can't run. The rule stays on.

## Requirements _(mandatory)_

### Functional Requirements

**Counting corrections**

- **FR-001**: wfctl MUST count the corrections of a finding's rule from the saved plan review rounds, using `wfctl corrections --plan <finding>`. It stores no new history.
- **FR-002**: Every finding linked by `Repeats` or `same_as` MUST count toward the same rule, whichever one is named. A finding with no link counts alone.
- **FR-003**: A finding MUST count once for each round where it's open and either its disposition is `applied` or `accepted`, or the next round that lists it says `fixed`. A finding first listed as `fixed` counts once. Reopening never lowers the count, and a carried `fixed` status never raises it.
- **FR-004**: The count MUST be unknown unless the history that matters is complete. That history runs from the round a reassessment names, or, with no reassessment, from the latest saved round that comes before the rule's first finding and lists none of the related findings, up to the latest round. It's incomplete if one of its reviews has no saved round, or the scan file can't show which reviews ran or whether one of them belongs to that history. The count is also unknown if no round lists the named finding, or if the latest reassessment names a round with no saved file. Nothing from before that history matters, with one exception: a lost round file, or a lost link between findings, makes the count unknown for every finding in the plan, even after a reassessment. A round file is lost if it's missing, if it can't be read, or if `plan.md` has a `Lost round` line for it. A link may be lost if the current report leaves out a finding that a saved round lists, or if a link names a finding that no saved round lists. A second scan section for a review that already has one isn't another review.
- **FR-005**: wfctl MUST print an unknown count as unknown, with the corrections it found and what is missing, and exit 1. It never prints an unknown count as zero.
- **FR-006**: A known count MUST exit 0 and list each correction's round, finding, and disposition. At 2 or more, the output says to reassess before another fix.
- **FR-007**: After a reassessment, the count MUST start from the baseline the reassessment sets: its round, and the corrections already made in that round. Every later correction counts, including one in the same round. A finding already listed as `fixed` in an earlier round adds nothing, and one first listed as `fixed` after the baseline counts once. wfctl changes no earlier record and still prints the total.
- **FR-008**: If the current report has no saved round, wfctl MUST say to record it first and give no count.
- **FR-009**: `wfctl corrections <rule>` MUST keep counting commits as it does today.
- **FR-010**: `/plan-review` MUST run the count before each fix, including a fix to `test-plan.md` made before a review starts, and record each fix as soon as it's made, before the next finding is counted. Two findings that share a rule are never fixed in one step. On an unknown count, the agent recovers the round or escalates, and makes no fix or reassessment until the maintainer answers. If a recorded answer already covers every reason wfctl prints, the agent applies it and doesn't ask again. A new reason needs a new answer, and "at least 2" still means the agent reassesses first.

**Security details**

- **FR-011**: `wfctl check security-findings` MUST exit 0 only when the trunk's setting allows security details. It refuses when the trunk or `origin`'s default branch is the branch checked out, and when no branch is checked out. Its answer matches `wfctl issue create --security` in the same clone.
- **FR-012**: `/plan-review` and `/speckit.tasks` MUST use that command in place of `git show`. Any exit other than 0, or a command that can't run, keeps the rule on.
- **FR-013**: The rule MUST stay in one place in `/plan-review` and cover the item, the escalation, the reassessment, and the answer. The test plan contract, the testing rubric, and `/speckit.tasks` point to it. One design record covers all four.
- **FR-014**: Where the rule is on, an escalation with no finding behind it MUST be named by its `E` ID.
- **FR-015**: Where the rule is on, the testing rubric MUST accept an `answered:` line that says who answered, where, and that the maintainer has the outcome.

**Questions for the maintainer**

- **FR-016**: A finding about a decision reserved for a named decision-maker MUST carry `- Waits on: <decision-maker>` in the report. The stop row of `/plan-review` reads that line, and a finding without it doesn't wait on anyone.
- **FR-017**: The plan identity and BLOCKER count lines in the report MUST NOT change, and the `plan-review` skill stays free of pipeline names.
- **FR-018**: `/speckit.tasks` MUST record an answer under the item in `plan.md` and as the test plan's `answered:` line. If an escalation has no item, only the `answered:` line is written.

**Instructions that agree**

- **FR-019**: `/plan-review` MUST grant `wfctl report-block` for `issue-comment` and `issue-edit`.
- **FR-020**: A revise run MUST be allowed to edit the `## Reassessment` section of `plan.md` for a finding that cites only `test-plan.md`, and does so before it runs `/test-planning`. The same holds for a BLOCKER fixed before a review starts.
- **FR-021**: `/plan-review` MUST carry the four wording fixes in gap 8 of #1190, and list every file a run may write in one place, including the round records.
- **FR-025**: Before another review's reviewers start, `/plan-review` MUST settle every open BLOCKER and undecided MAJOR in the last report, whichever file it cites. Each one is fixed, deferred, or rejected with its evidence, or is waiting on a named person. MINOR findings stay with #1184 (#1190 comment 7744361727; the maintainer, in the conversation, 2026-12-16).

**Live evidence**

- **FR-022**: Each of scenarios 1 to 3 MUST have its result on #1190, as passed or linked to a bug, with the commit it ran on. A scenario is run again if its text changes.
- **FR-023**: The result of an edit to `test-plan.md` alone MUST be recorded on #1190 and linked to #912. What the status showed is recorded separately from whether tasks were written.
- **FR-024**: A live run MUST show the reassessment before a third fix, the stop on an unknown count, and a security finding written as an ID only.

## Key Entities _(include if feature involves data)_

- **Saved round**: one file for each recorded plan review, with each finding's ID, status, disposition, and links, and when it was recorded. #1182 delivers it.
- **Correction**: one fix of one finding, counted from the saved rounds.
- **Reassessment**: the section of `plan.md` where the agent reconsiders the approach and names its round and the corrections already made in it.
- **Waits on line**: the line in a report that names who decides a finding.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In every test history where a rule was corrected twice, the third fix waits for a reassessment, including when an earlier finding is open again.
- **SC-002**: In every generated history, the count is either unknown or at least the number of fixes made since the last reassessment. A missing or unreadable round file always makes it unknown. The histories under "Limits" in `data-model.md` are the exception, since the files hold no trace of what's missing.
- **SC-003**: In every clone setup where the branch tries to turn the security rule off for itself by checking out or pointing at its own copy, the rule stays on.
- **SC-004**: An answer given once during `/speckit.tasks` is found by every later step that reads it, and the maintainer isn't asked again.
- **SC-005**: All 3 scenarios and the test-plan-only edit have a result on #1190 with the commit they ran on.

## Validation Strategy _(mandatory)_

1. `uv run wfctl verify` passes on committed code. It runs the tests, `ruff`, `mypy`, the release note check, and the import check.
2. The cases in `test-plan.md` pass, and each one marked as failing before has that failure recorded.
3. `uv run wfctl install-skills --agent claude` installs the edited commands, and live sessions exercise them for FR-022 to FR-024.
4. `uv run wfctl arch check` and `uv run wfctl doctor` are clean.

## Assumptions

- Pre-specify design context loaded from `specs/1190-plan-review-gaps/design.md`.
- #1182 merges before any edit to `/plan-review`, the report format, or the testing review, and keeps the round fields this count reads.
- The reviewer decides whether two findings are the same kind of defect. If it misses a link, the finding counts alone, as it does today.
- An agent that points `origin/HEAD` at some other branch it pushed can still turn the security rule off. `security-findings-filing-opt-in` already accepts that limit.

## Out of Scope

- The fix for a test plan edit that leaves plan review marked done (#912), and evidence freshness in general (#502).
- Where security details in the review reports can be stored (#1175).
- MINOR findings (#1184).
- Counting review rounds to decide whether another review is allowed (#1224).
- Whether the PR body lists what was decided about each finding. The maintainer decides that once #1182 merges.
