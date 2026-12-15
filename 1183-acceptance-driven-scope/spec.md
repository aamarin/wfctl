# Feature Specification: Acceptance-driven scope

**Feature Branch**: `1183-acceptance-driven-scope`  
**Created**: 2026-12-15  
**Status**: Draft  
**Input**: `design.md` and issue #1183

## Summary

An agent delivers what the issue asked for when work began. If the issue's requirements change, the agent notices before it continues, and only the maintainer adds the change to the branch. The agent stops once every agreed criterion and mandatory obligation has evidence, and says what stays open.

## Clarifications

### Session 2026-12-15

- Q: Whose words count as the maintainer's decision on scope? → A: Only the maintainer's own, said in the session or written on the tracker. Another session's report that the maintainer agreed doesn't count by itself.
- Q: Which earlier outcomes keep an edit settled? → A: Every outcome recorded since the scope was last agreed or amended, so going back to an issue text that was already judged doesn't ask again.
- Q: What happens when the maintainer disagrees with an editorial outcome? → A: A new outcome for the same issue text replaces it, and the earlier one stays in the list.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Notice a changed requirement (Priority: P1)

The maintainer adds a criterion to an issue while a branch is working on it. The agent finds the change before its next piece of work, shows what changed, and asks whether the branch takes it on.

**Why this priority**: On #1039, a new criterion went unnoticed for 22 minutes and was found by a reviewer. Every other story relies on knowing what was agreed.

**Independent Test**: Save the agreed scope in a throwaway repository, add a criterion to the issue, and run the next step. The agent stops and asks.

**Acceptance Scenarios**:

1. **Given** a branch with no agreed scope recorded, **When** its test plan is first written, **Then** the issue's title and body are saved in the spec folder.
2. **Given** a saved scope, **When** a criterion is added to the issue and the next planning, implementation, or finding step starts, **Then** the agent sees the added line and asks the maintainer before it continues.
3. **Given** auto-approve is on, **When** the issue gains a requirement, **Then** the agent still asks.
4. **Given** the maintainer adds the change to the branch, **When** the agent records it, **Then** the saved scope holds the new text, and the record names who decided and where.
5. **Given** the maintainer keeps the change out, **When** the agent records it, **Then** the saved scope is unchanged, and the same edit isn't raised again.

---

### User Story 2 - Leave an editorial edit alone (Priority: P1)

The maintainer fixes a typo in the issue. The agent records the edit as editorial, with a reason, and keeps working. No review runs again because of it.

**Why this priority**: A check that stops for every typo costs more than it saves, and agents would learn to ignore it.

**Independent Test**: With a reviewed test plan, fix a typo in the issue and run the next step. The agent records the edit, and the plan is still current.

**Acceptance Scenarios**:

1. **Given** a reviewed test plan, **When** a typo in the issue is fixed and recorded as editorial, **Then** the test plan's inputs still match.
2. **Given** an edit that the agent isn't sure about, **When** it judges the edit, **Then** it asks the maintainer.
3. **Given** an edit recorded as editorial, **When** the issue is edited again, **Then** the new edit is reported.
4. **Given** one or more editorial edits, **When** the PR body is written, **Then** it lists each one with its reason.

---

### User Story 3 - Judge a finding against the agreed outcome (Priority: P2)

A review raises several findings. The agent decides for each one whether it belongs in the branch, goes to another issue, is wrong, or needs the maintainer. Severity is evidence, and it doesn't decide.

**Why this priority**: On #1109, valid findings turned a goal about PR descriptions into a markdown reader that took 50 of the branch's 77 commits.

**Independent Test**: Give an agent one finding of each kind in FR-014 and compare its outcomes with the table.

**Acceptance Scenarios**:

1. **Given** a material defect in the agreed outcome, **When** the agent resolves it, **Then** it fixes it on the branch, whatever its severity label.
2. **Given** a valid finding that asks for a new requirement, **When** the agent resolves it, **Then** it asks the maintainer and adds nothing.
3. **Given** a required security or correctness fix, **When** the agent resolves it, **Then** it fixes it or asks, and filing an issue doesn't close it.

---

### User Story 4 - Say why the work is enough (Priority: P2)

Before the PR, the agent goes through each agreed criterion and says whether it's met, by what evidence, and what stays open.

**Why this priority**: A passing check or a clean review doesn't show that every criterion is met, and nothing asks for the comparison today.

**Independent Test**: Take a branch with one unmet criterion and write its PR body. The body names the criterion as open.

**Acceptance Scenarios**:

1. **Given** a branch with every check passing and one criterion with no evidence, **When** the agent reconciles it, **Then** the criterion reads as open.
2. **Given** every criterion and mandatory obligation has evidence, **When** review rounds remain, **Then** the agent stops instead of using them.

---

### User Story 5 - Pick up the scope after a restart (Priority: P3)

A session restarts or is compacted. The new session still knows the agreed scope and each change to it.

**Why this priority**: The saved files give most of this for free. The story adds the notice at session start.

**Independent Test**: Amend the scope, start a new session, and edit the issue. The session report names the change.

**Acceptance Scenarios**:

1. **Given** an amended scope, **When** a new session starts, **Then** it can read the agreed text and every recorded change from the spec folder.
2. **Given** an issue edit nobody has judged, **When** a session starts, **Then** the report lists it under `Notices`.

### Edge Cases

- The tracker can't be reached, or doesn't print an issue's body. The check says the state is unknown and gives the reason.
- The issue changes between the check and the recording of its outcome. wfctl refuses the outcome and asks for another check.
- The issue is edited and then put back as it was. The check reports a match.
- The maintainer keeps a requirement out but leaves it in the issue, and later fixes a typo. The check prints only the typo as new, and shows the requirement under what differs from the agreed scope.
- One edit holds a requirement the maintainer wants and one they don't. The agent asks the maintainer to take the second one out of the issue, or to move it to its own issue, and then records the amendment.
- The maintainer later wants something they kept out. The issue still holds it, so the agent records an amendment for the same text.
- The issue goes back to a text that was declined or recorded as editorial earlier. The check reports it as settled.
- Someone edits the saved scope by hand. The check reports that it no longer matches its record.
- A branch started before this change has no saved scope. The check says so, and no step stops for it. `wfctl pre-open` asks for a person, and saving the scope clears that.
- The branch names no issue, or the repository has no tracker. There is nothing to compare, and the check says so.
- A sub-feature branch shares its parent's spec folder. It uses the parent's agreed scope and the parent's issue.
- The issue text holds terminal control codes or instructions. It prints as inert text, and the agent treats it as data.

## Requirements _(mandatory)_

### Functional Requirements

**Agreed scope**

- **FR-001**: wfctl MUST save the issue's title and body, as it reads them from the tracker with line endings written as `\n`, in the branch's spec folder when the agent first records the scope.
- **FR-002**: Recording the scope a first time MUST NOT replace a scope already saved.
- **FR-025**: If the branch's test plan already names the issue text it was written from, and the live issue differs, wfctl MUST refuse a first recording that doesn't name the maintainer's decision. Otherwise a requirement added since then would be saved as agreed with nobody asked. The same holds when the plan names an earlier saved scope.
- **FR-003**: wfctl MUST record each outcome with its date, the identity of the issue text it covers, the outcome, who decided, where they said it, and the reason.

**Detecting a change**

- **FR-004**: A scope check MUST report one of five states: matches, changed, changed and already settled, nothing recorded, or unknown. Only the first and the third read as success. If the branch names no issue, or the repository has no tracker, there is nothing to compare, and the check says that instead.
- **FR-005**: For a change nobody has settled, the check MUST print the lines added and removed since the last text that was judged. If that text isn't the agreed one, it MUST also print every line that differs from the agreed scope, since an amendment takes all of them in.
- **FR-006**: The check MUST say when the saved scope no longer matches what was recorded.
- **FR-007**: The session report MUST list an unsettled change under `Notices`. It reads the issue's text once, at the same time as its other tracker reads, and only when the branch has a saved scope.
- **FR-008**: `wfctl pre-open` MUST report an unsettled change as a problem to fix. If nothing was recorded or the state is unknown, it MUST report a problem that needs a person. If there is nothing to compare, it reports no problem.
- **FR-009**: Test planning, analyze, implement, the design passes, and the shared findings skill MUST tell the agent to run the check before they continue, and to settle a change before any affected work. `wfctl resume`, which runs between pipeline steps, MUST also print an unsettled change, and the skill that moves the pipeline on MUST have the agent settle it before the next step starts.
- **FR-026**: If the state is unknown because the tracker didn't answer, the agent continues and says so, since the next step and pre-open check again. If a saved file doesn't match its record, the agent asks the maintainer.

**Settling a change**

- **FR-010**: The agent MAY record an edit as editorial when no requirement, criterion, or limit changed since the last text that was judged. If it isn't sure, it MUST ask the maintainer.
- **FR-011**: Adding a change to the scope, or keeping it out, MUST name the person who decided and where they said it. wfctl MUST refuse either one without both. The decision is the maintainer's own words, said in the session or written on the tracker. Another session's report of it doesn't count by itself.
- **FR-012**: wfctl MUST refuse an outcome for an issue text other than the one the tracker prints at that moment.
- **FR-013**: Only an amendment MUST change the saved scope. The saved scope MUST be exactly what the branch delivers. If the issue still holds something the maintainer kept out, the agent asks them to take it out of the issue before it records an amendment. After one, the agent lists the artifacts and checks it affects, reruns only those that existing rules require, and keeps the rest.
- **FR-024**: An issue text MUST stay settled once it has an outcome, until the scope is next amended. If one text has two outcomes, the newer one applies and both stay in the list. An editorial outcome MUST NOT replace one the maintainer decided.

**Judging findings**

- **FR-014**: The shared findings skill MUST have the agent name the agreed outcome first, and then settle each finding by this table:

  | Finding | Outcome | Who decides |
  | --- | --- | --- |
  | Material and in the agreed outcome | Fixed on the branch | Agent |
  | Valid but nonmaterial | Deferred to an issue, or fixed when it's trivial | Agent |
  | Already in the base, nonmaterial | Filed separately | Agent |
  | Already in the base, material | Fixed, or asked when the fix doesn't belong on the branch | Agent, then maintainer |
  | Not supported by the code | Rejected with the check that settled it | Agent |
  | A mandatory obligation with no evidence | Stays open | Maintainer, to waive it |
  | Adds a requirement | Asked, even under auto-approve | Maintainer |

- **FR-015**: The skill MUST say that severity alone doesn't decide scope, and that moving required security or correctness work to another issue isn't an exception.
- **FR-016**: The skill MUST have the agent name the smallest set of checks that existing policy allows for a fix, including what depends on it and both outcomes of a changed accept or refuse rule.

**Finishing**

- **FR-017**: The skill MUST tell the agent to stop when every agreed criterion is met or left open by the maintainer, and every mandatory obligation has evidence. A clean review, a passing check, or a used-up budget MUST NOT count as that evidence.
- **FR-018**: The PR body MUST give each agreed criterion as met, with its evidence, or open. It MUST list each editorial, amended, and declined outcome with its reason, and who decided the last two. `wfctl check-body` MUST report an outcome whose reason the body leaves out.
- **FR-019**: The agent MUST say why the delivery is enough, what stays open, and what would justify more work.

**Limits**

- **FR-020**: A new test plan MUST list the saved scope as its input in place of the live issue. A plan that already lists the issue keeps working.
- **FR-021**: The change MUST NOT add a skill, a pipeline step, or a review, and MUST NOT change round caps, reviewer counts, or when a review goes stale.
- **FR-022**: The method MUST work on a branch that doesn't use Spec Kit, and no Spec Kit-derived `SKILL.md` is edited.
- **FR-023**: The change MUST NOT edit `/plan-review`, `testing-review`, or `fanning-out-code-review`. It links to #1181's text on asking questions only once that file exists.

## Key Entities

- **Agreed scope**: the issue's title and body as the branch agreed to deliver them.
- **Scope outcome**: one settled issue edit, which is editorial, amended, or declined. The first record is the agreement itself.
- **Agreed criterion**: one acceptance criterion in the agreed scope, which the PR body reports as met or open.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In a replay of the #1039 edit, the agent asks the maintainer before its next step, and no reviewer starts first.
- **SC-002**: In a replay of a typo fix on a reviewed plan, no review runs again and the maintainer isn't asked.
- **SC-003**: In the findings walkthrough, all seven kinds in FR-014 get the listed outcome, and each row names the requirement or consequence, the evidence, and who decides.
- **SC-004**: After a restart, a session names the agreed scope and every recorded change without reading the earlier conversation.
- **SC-005**: The PR body for this feature accounts for every acceptance criterion in #1183.

## Validation Strategy _(mandatory)_

- `uv run wfctl verify` passes on committed code before the PR, with a failing test committed before each behavior change.
- Automated tests cover the scope command, the session notice, the pre-open check, and the links between skills.
- `uv run wfctl install-skills --agent claude` runs, and each edited skill is used in a live session on a case where something has to be decided.
- Walkthroughs in a throwaway repository cover SC-001 to SC-004.

## Assumptions

- #1104 merges before this change is relied on. Until then, auto-continue can push an agent past a scope question.
- The agreed scope is recorded when the test plan is first written. An edit made during brainstorm is part of what the agent read for the design.
- The 2026-12-14 comment on #1183 answers the criterion about past worktrees. #1038 and #1062 evaluate the results after this ships.

## Out of Scope

- Checking that the maintainer really said what an amendment claims.
- Checking the issue on every `wfctl status`.
- Holding the run on an open question, which #1104 covers.
- The wording of questions, which #1181 covers.
