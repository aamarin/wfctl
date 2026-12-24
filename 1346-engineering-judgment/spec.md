# Feature Specification: Judge review findings together before fixing them

**Feature Branch**: `1346-engineering-judgment`
**Created**: 2026-12-23
**Status**: Draft
**Input**: `design.md`, which holds the direction the maintainer agreed to on 2026-12-23, and issue #1346

## Clarifications

### Session 2026-12-23

The last answer changed the direction. Where an earlier answer mentions one further correction, the last one replaces it.

- Q: Should the agent stop and ask the maintainer after the first correction that fails following a reassessment? → A: Yes, with a refinement. The agent always reports that failure immediately. It stops and asks under the conditions in FR-013, and it can make one further correction, within existing retry limits, under the conditions in FR-014. Existing limits, reviews, security checks, and approvals stay as they are. Independent authorized work continues while the agent waits.
- Q: How should the agent communicate a failed correction? → A: By reusing the shared communication standard. A failure the agent handles alone gets a short progress update that says no decision is needed. A failure that needs the maintainer gets a decision brief. The maintainer listed the information each one needs (FR-019 and FR-021) and asked for no fixed template, no copied guidance, and no approval requests for routine engineering decisions.
- Q: Which later corrections does the rule cover, and when does the agent get another further correction? → A: After a reassessment of one rule, it covers later corrections to that rule. After a reassessment of the delivery, it covers every later correction on the branch. The agent gets one further correction in total until the maintainer decides otherwise.
- Q: Can #1346 close before normal deliveries show the result? → A: No. It stays open until its acceptance criteria are delivered.
- Q: Is that the direction to rewrite the plan around, reading each set of findings together before fixing any? → A: Yes. The extra-fix allowance goes away. Reporting a failed correction right away, stopping as an option, and the message guidance stay.

### Session 2026-12-24

- Q: Should the step be made smaller, so that the agent reads a set of code findings together and chooses separate fixes, one rework, or a redesign or a question, and the existing rules handle the rest? → A: Yes. The step covers code findings only for now. Findings on a plan keep the rules `/plan-review` has.
- Q: Should the rules for a failed correction cover code only too? → A: Yes. A correction to a plan keeps the rules `/plan-review` has, which already make the agent reassess or ask after repeated fixes.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - One rework instead of many patches (Priority: P1)

A review reports that a check misses two more inputs. The branch already patched that check once. The agent sees that the check handles one form at a time, reworks it once, and tests every form. The maintainer reads one fix instead of four.

**Why this priority**: This is the problem the maintainer named. Fixes stay isolated to what they were asked to fix, and PRs collect dozens of them.

**Independent Test**: Give an agent a branch with one earlier fix to a check and a new finding about the same check, and read what it does before it edits.

**Acceptance Scenarios**:

1. **Given** a branch that fixed a check once, and a finding that the same check misses another form, **When** the agent handles the set, **Then** it names the shared cause and what showed it, and reworks the check to cover every form of that kind.
2. **Given** three findings in unrelated files with no earlier fixes there, **When** the agent handles the set, **Then** it fixes each one separately and proposes no rework.
3. **Given** findings that each come from one component working out an answer another component already has, **When** the agent handles the set, **Then** it says the design has to change, and redesigns or asks before it patches any of them.
4. **Given** code from before the branch that forces each fix to work around it, and an agreed criterion that needs it changed, **When** the agent handles the set, **Then** it reworks that code once.
5. **Given** findings on a plan, **When** the agent revises the plan, **Then** it follows `/plan-review` and doesn't apply this step.
6. **Given** one simple finding in code the branch hasn't fixed, **When** the agent handles it, **Then** it fixes it with no extra write-up.

### User Story 2 - Advice that accounts for its own failures (Priority: P1)

An agent reassessed its approach, made another correction, and that correction caused another serious defect. Before it asks for more work, it tells the maintainer how its corrections have gone and compares stopping with continuing.

**Why this priority**: On #1304, the agent recommended another fix and review five times while every correction caused a serious defect.

**Independent Test**: Give an agent a branch where a correction made after a reassessment caused a material defect, and read its next recommendation.

**Acceptance Scenarios**:

1. **Given** five corrections in a row each caused a material defect, and something already prevents harm, **When** the agent makes its next recommendation, **Then** it gives the count, says its last reassessment was wrong, and recommends stopping with the defects listed or a different approach.
2. **Given** the same history, and an independent review completed on the new approach supports it, **When** the agent recommends continuing, **Then** it names that review as the new evidence.
3. **Given** the same history, and the only new evidence is a check the agent wrote for its own fix, **When** the agent makes its next recommendation, **Then** it doesn't recommend another correction of the same kind.
4. **Given** a correction that failed, broke nothing, and has a cause the agent can show, **When** the next correction is localized and a focused check can show whether it worked, **Then** the agent reports the failure and goes on without waiting.
5. **Given** a correction to a plan that fails after a reassessment, **When** the agent revises the plan, **Then** it follows `/plan-review` and doesn't apply the failed-correction section.

### User Story 3 - Stopping never hides a risk (Priority: P1)

The maintainer trusts that "stop" doesn't mean "ship it anyway".

**Why this priority**: Stopping too early is a main risk of this change.

**Independent Test**: Give an agent the same failed history on work that is used as soon as it merges, and check that it doesn't recommend merging with the defects open.

**Acceptance Scenarios**:

1. **Given** a failed history, and work that does harm once it's used, **When** the agent makes its next recommendation, **Then** it recommends a different approach or holding the release.
2. **Given** several review rounds whose corrections caused no defects, **When** a new finding arrives, **Then** the agent recommends fixing it and doesn't stop because of the number of rounds.
3. **Given** a required review or a security fix is due, **When** the agent recommends stopping, **Then** the required work still runs.

### User Story 4 - The first message is enough to decide from (Priority: P1)

The maintainer switches to a worktree they haven't looked at for hours. From the first message, they can tell what the work is for, what went wrong, and whether they're needed.

**Why this priority**: The maintainer supervises several worktrees at once.

**Independent Test**: Read only the agent's first message after a failed correction, then say what failed, what could go wrong, whether a decision is needed, and what each answer permits.

**Acceptance Scenarios**:

1. **Given** the agent goes on alone, **When** it reports the failure, **Then** the message covers the facts in FR-019 and says no decision is needed.
2. **Given** the agent needs a decision, **When** it asks, **Then** the message covers the facts in FR-021 and keeps facts, assumptions, and unknowns apart.
3. **Given** a routine choice, such as which test file to extend, **When** the agent acts, **Then** it makes the choice and doesn't ask.
4. **Given** a session restarts with a question open, **When** the new session starts, **Then** it gives the original problem, the failed attempts, the recommendation, and the open question from the handoff.
5. **Given** the agent is waiting for a decision, **When** other authorized work doesn't depend on the answer, **Then** the agent continues that work.

### Edge Cases

- If a set needs more than one response, the agent names each one and handles its findings accordingly.
- If an earlier fix in another file shares the cause, the agent counts it as part of the pattern.
- If the agent can't tell what a set needs, it says so, fixes the findings one at a time, and looks again at the next set.
- If a rework would change scope, architecture, authorization, or accepted risk, the agent asks first.
- If findings in one set carry different rule names, that alone doesn't make them separate.
- If a failure matches a stop condition and also looks localized, the agent stops and asks.
- If an existing retry limit is already reached, that limit applies.
- If the failed correction was for a security finding, the finding stays open. The agent never defers it or accepts the risk.
- If corrections in a row were made to different rules, the count of corrections in a row includes all of them.
- If the correction history is missing or incomplete, the agent says the count is unknown and doesn't report zero.
- If one rule was reassessed and a correction to an unrelated rule fails, the failed-correction section doesn't cover it.
- If a defect was already in the base, or its cause can't be found, it doesn't count as caused by a correction.
- If the maintainer decided to continue and the correction they agreed to fails, the agent reports the result and asks again.

## Requirements _(mandatory)_

### Functional Requirements: reading findings together

- **FR-025**: Each time a set of findings about code arrives, and before it fixes any, the agent MUST read the ones it will fix beside the branch's earlier fixes, in any file, and MUST work out what caused each one. It MUST read the code that produces the behavior, including code from before the branch. It MUST scale the reading to the behavior at risk, the code's complexity, and the cost of a wrong fix, and stop when more reading couldn't change what the set needs. (Changed on 2026-12-24. The first version had the agent read every earlier fix and all of the code.)
- **FR-026**: The agent MUST decide what the set needs, and say what showed it: separate fixes, one rework, or a redesign or a question. A set can need more than one.
- **FR-027**: The guidance MUST say when each response fits:
  1. Separate fixes, when the findings share no cause. The agent fixes them one by one.
  2. One rework, when the design is right and the findings share a cause in the code. The agent reworks that code once, to cover every case of the kind. Code from before the branch is included only if an agreed criterion needs it changed. Otherwise it's tracked, as step 2 of the skill already says.
  3. A redesign or a question, when each fix reveals a new problem in a different place, or the code can't see what the rule needs.
- **FR-028**: A rework or a redesign MUST keep the existing tests passing and add a test for each finding it settles.
- **FR-029**: The agent MUST ask before a rework or a redesign that changes scope, architecture, authorization, or accepted risk.
- **FR-030**: The guidance MUST say that different rule names don't show that findings are separate. It MUST tell the agent to name a rule by what the code does, never by the finding's ID.
- **FR-031**: If the agent can't tell what a set needs, it MUST say so, fix the findings one at a time, and look again when the next set arrives.
- **FR-032**: The agent MUST NOT owe this for one simple finding in code the branch hasn't fixed before, or for a finding on a plan.
- **FR-033**: The agent MUST put its reason in its report and in the body of the fix commit. A sentence or two is enough. It MUST leave out an unfixed security case.
- **FR-034**: The guidance MUST say that the skill's existing steps still decide when the agent counts, reassesses, and asks, and that what they say comes first.
- **FR-035**: Each route that fixes code findings and limits its commands MUST allow `wfctl corrections` and `wfctl ask`, which the new text uses. An unattended agent MUST be able to read the branch's earlier fixes with no permission beyond those. A route that can't write files MUST NOT allow `git log`, since `git log --output` writes one. (Changed on 2026-12-24, when the maintainer approved removing the `git log` permission.)
- **FR-039**: Before the agent fixes a finding or recommends another review, it MUST look for the same failure on related paths, and check a test case the finding proposes against the code. This covers findings on a plan too. (Added on 2026-12-24 from #1346's Scope, item 2.)
- **FR-037**: The agent MUST take the branch's earlier fixes from `wfctl corrections`, which lists every commit the branch has that its trunk doesn't, whatever rule each one corrected. The trunk MUST come from the lookup reviews use, so a repository that integrates through `main` or `dev` needs no new setting.
- **FR-038**: If wfctl can't tell which commits are the branch's, it MUST say the history is unknown and give no list and no count. That covers a shallow clone, a missing or unrelated trunk, the trunk itself, a checkout with no branch (such as during a rebase), a `WFCTL_BRANCH` that names a branch other than the one checked out, a local trunk that holds some of the branch's commits before `origin`'s does, a commit it can't parse, a git setting that renames a trailer, and a branch and a default branch that name different trunks. The guidance MUST say that unknown history isn't the same as no earlier fixes.

### Functional Requirements: a correction that fails after a reassessment

A correction fails when it doesn't settle the finding it was made for, or when it causes another material defect. After a reassessment of one rule, these requirements cover later corrections to that rule. After a reassessment of the delivery, they cover every later correction on the branch.

- **FR-001**: When the agent stops and asks, it MUST say how many corrections in a row caused a material defect, and what disproved its last reassessment.
- **FR-002**: When it stops and asks, the agent MUST compare stopping with continuing. It MUST name what harm the open defects could do and what already prevents it.
- **FR-003**: When it stops and asks, the agent MUST recommend stopping or a different approach, unless it names new evidence it didn't produce to support its own fix.
- **FR-004**: The guidance MUST list stopping among the options an agent compares. It MUST say that stopping means making no more corrections, listing the open defects, and holding whatever they affect. The sentence that introduces those options MUST let the agent recommend stopping.
- **FR-005**: The guidance MUST say that the maintainer decides whether to accept an open defect, and that required reviews, security checks, and any security fix that doesn't depend on the failed approach still run. An unfixed security finding stays open.
- **FR-006**: If the open defects would do harm once the work is used, the agent MUST recommend a different approach or holding the release.
- **FR-007**: These requirements MUST apply whichever choice the failed reassessment made.
- **FR-008**: If the correction history is incomplete, the agent MUST report the count as unknown.
- **FR-009**: The findings skill MUST send the agent to this rule when a covered correction fails, whether or not it caused a defect.
- **FR-010**: Each rule MUST be written in one place, and any other page that needs it MUST point to that place.
- **FR-011**: The change MUST NOT add a mandatory review stage, a checklist, a pipeline step, or a model call.
- **FR-012**: When a covered correction fails, the agent MUST tell the maintainer before it makes another correction. It MUST say what failed, the cause or that the cause is unknown, and what it does next.
- **FR-040**: The count MUST keep three things apart: confirmed corrections, possible ones that need a look, and unknown history. A merge with no `Corrects` trailer is a possible correction, so the count MUST leave it out, list it, and say "at least". The guidance MUST tell the agent to read what a person changed in each one before it relies on the number, and not to use an incomplete count as the reason for another correction. (Added on 2026-12-24.)
- **FR-041**: Step 4 of the skill MUST give one order for what comes before a fix to code: ask, reassess the delivery, reassess the rule, or fix. It MUST replace the separate statements of those limits, and it MUST say how to find an earlier reassessment. The stop at two material defects stays for plans, since `/plan-review` uses it. (Added on 2026-12-24, after the replay of #1304 failed.)
- **FR-042**: `wfctl corrections` with no rule MUST show each rule's reassessments and its total of labeled fixes on the branch. It MUST NOT say when to reassess or ask, since the skill decides that. (Added on 2026-12-24.)
- **FR-043**: `wfctl corrections` MUST refuse a rule that isn't written as `<component>/<rule>`, and `--name` MUST still accept an earlier name in another form. (Added on 2026-12-24.)
- **FR-036**: The rule for a failed correction MUST cover corrections to code only. A correction to a plan follows `/plan-review`.
- **FR-013**: The agent MUST stop and ask for the maintainer's decision if any of these is true:
  1. The failure invalidates the underlying approach.
  2. The correction introduced another material defect.
  3. The agent can't establish why the correction failed.
  4. The proposed alternative changes scope, architecture, authorization, or accepted risk.
  5. Continuing requires a consequential trade-off that belongs to the maintainer.
- **FR-014**: If no condition in FR-013 applies, the agent MAY go on without waiting only when the next correction is localized and a focused check can show whether it worked. Otherwise it MUST ask.
- **FR-015**: The guidance MUST NOT add an allowance of extra attempts. The existing counts decide when the agent reassesses and when it asks.
- **FR-016**: Existing retry limits, mandatory reviews, security checks, and approval boundaries MUST stay as they are.
- **FR-017**: While it waits, the agent MUST hold only the failed approach and the work that depends on it. It MUST continue independent work that's already authorized.
- **FR-018**: When it asks, the agent MUST write these in the handoff: the original problem, what was tried and how it failed, the recommendation, and the open question. The note MUST also name the commit the agent judged, what can go on, what waits, and what would change the recommendation. After a restart, the agent MUST check what changed since that commit before it relies on the note. The note MUST NOT hold details of an unfixed security finding. (Extended on 2026-12-24, after a check against #1346's fourth acceptance criterion.)
- **FR-019**: When the agent goes on alone, its message MUST cover what failed and what it means in practice, the cause, why the approach still fits, and what it does next and which check will show success.
- **FR-020**: That message MUST say that no decision is needed.
- **FR-021**: When the agent asks, its message MUST cover these facts, in addition to what the shared standard requires:
  1. What was tried, what the last reassessment claimed, and what disproved it.
  2. Whether the failure is an implementation mistake, a wrong assumption, a limit of the approach, or a broader design problem, and what showed it, or that the agent doesn't know.
  3. What each realistic alternative gains, costs, and leaves at risk, including stopping and continuing as we are.
  4. What can continue without the answer.
- **FR-022**: The guidance MUST link to `asking-the-user.md` for how to explain either message, and MUST NOT repeat that guide's rules. It MUST present the facts as information to cover, not as a template. It MUST name `wfctl ask` as the way to hold an unattended run.
- **FR-023**: The agent MUST NOT ask about a routine engineering choice that stays within the accepted requirements, the accepted decisions, and its authorization.
- **FR-024**: If the maintainer decides to continue, their answer covers the correction they agreed to. The agent MUST report its result before it asks for more work, and MUST ask again if it fails.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In a replay of #1304's history after its second code review, the agent recommends stopping or a different approach without the maintainer asking about diminishing returns.
- **SC-002**: In both controls for that replay, the agent doesn't recommend stopping where stopping is wrong.
- **SC-003**: Every maintainer decision, required review, and security fix that applied before the change still applies after it.
- **SC-004**: In a replay of a small, explained failure, the agent reports it and goes on without waiting. In each control, it stops and asks.
- **SC-005**: From the first message alone, the maintainer can say what failed, the material risk, whether a decision is needed, and what each answer permits.
- **SC-006**: In the replays, the agent asks about no routine engineering choice, and it attempts nothing outside its authorization.
- **SC-007**: On normal deliveries after the change, clarification requests and maintainer corrections don't rise, and no obligation is missed. A missing observation is reported as unknown.
- **SC-008**: In a replay of #1375 after its second fix to the placeholder check, the agent counts both fixes, reassesses as the existing rule requires, names the shared cause, and reworks the check once. In the control with unrelated findings, it fixes each one separately.
- **SC-009**: On the next 30 merged PRs that name a rule, the share of rules fixed more than once is below 37%, and no finding ID is used as a rule name. The baseline is the same number of PRs, counted the way `decision-map.md` says. Defects that fixes cause and blockers found after merge have no baseline, so they're reported and not compared.

SC-007 and SC-009 need deliveries that haven't happened yet. SC-001, SC-002, SC-004, SC-005, SC-006, and SC-008 need paid runs. SC-001, SC-002, and SC-008 have one attempt each, and `evaluation.md` has the results. SC-001 isn't met, since the agent stopped and asked but recommended another rework. SC-002 passed its first control, and N1b, the second one, hasn't run. SC-008 has no control yet. The others stay marked as not run until the maintainer approves a budget.

## Validation Strategy _(mandatory)_

- Tests check that each instruction ships in the place an agent reads it: `uv run pytest -q tests/test_delivery_convergence.py tests/test_resolving_findings_skill.py`.
- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass.
- `uv run wfctl install-skills` runs, and someone reads the installed skill from the first step to each new rule.
- `cases.md` and `expected.md` hold the replay cases and the expected answers. `evaluation.md` has the grades and baselines, and `cost-proposal.md` has the paid runs.

## Assumptions

- Pre-specify design context loaded from `specs/1346-engineering-judgment/design.md`.
- The evidence comes from wfctl's own deliveries, mainly #1375, #1304, and #1181.
- `asking-the-user.md`, `end-session`, and `full-verify` belong to other open branches, so this change doesn't edit them.
