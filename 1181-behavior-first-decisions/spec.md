# Feature Specification: Agents ask about behavior, not implementation

**Feature Branch**: `1181-behavior-first-decisions`
**Created**: 2026-12-15
**Status**: Draft
**Input**: `design.md` and issue #1181

## Clarifications

### Session 2026-12-15

- Q: Under auto-approve, do the rules change when a run stops for the user? → A: No. The rules say who decides and how to ask. The step that reached the question says whether the run stops, as it does today.
- Q: How many sessions does each evaluation case run? → A: One with the rules and one without. If the session with the rules fails the case, run it two more times and report all three results.
- Q: Do the rules repeat when an agent stops, continues, or needs authorization? → A: No. The maintainer narrowed #1181 to how agents communicate decisions. Existing workflow rules decide the rest.
- Q: Can one message ask for more than one approval? → A: Yes, when the approvals are independent. Each one is its own question and needs its own answer.
- Q: What does an agent do when it can't tell who decides? → A: It checks the requirements and accepted records that apply, and treats the decision as the user's only if they don't settle it.
- Q: What does the shipped text call the person who decides? → A: The user.
- Q: When is a routine correction the agent's? → A: When it stays within the accepted requirements, the architectural decisions, and the authorization the agent already has. Changing no requirement isn't enough on its own.
- Q: How often does an agent show an unanswered question? → A: Once in each session, including after a restart. A hook's message never makes the agent repeat it.
- Q: What happens to evaluation results when the rules change? → A: They're kept and shown apart from the results after the change. A later pass never replaces a failure.
- Q: When is the pilot criterion met? → A: Only after the pilot has happened in normal deliveries.
- Q: At the review round limit, what does wfctl tell the agent to ask? → A: Whether the user accepts the unreviewed commits without a review. The message names each commit, and the agent runs the sign-off only once the user authorizes it.
- Q: When does an unattended clarify run ask the user? → A: After the step is finished and every question it couldn't settle is recorded.

### Session 2026-12-16

- Q: Does an agent ask now about a decision the current work doesn't depend on? → A: No. It says which issue will settle the question and records it there. A decision that affects the current work's security requirements, acceptance criteria, or architectural decisions is never put off.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Understand a decision from one message (Priority: P1)

A maintainer running several worktrees reads a question from an agent. They know
what happens today, why it matters, what the agent recommends, and what they're
deciding. They don't have to read the code or ask another tool to explain it.

**Why this priority**: This is the problem on #1181. Every unclear question costs
the maintainer a second explanation.

**Independent Test**: Give a new session a case from the issue that needs the
maintainer, and read the question it asks.

**Acceptance Scenarios**:

1. **Given** a decision that belongs to the maintainer, **When** the agent asks,
   **Then** the message gives the current behavior, its effect, and a
   recommendation before any implementation detail, and asks for one decision.
2. **Given** evidence that doesn't support one option, **When** the agent asks,
   **Then** it says so instead of inventing a recommendation.
3. **Given** a review group out of rounds with unreviewed commits, **When** the
   agent asks for another round, **Then** it doesn't also ask the maintainer to
   accept those commits.
4. **Given** a question the maintainer has read, **When** they ask for detail,
   **Then** the agent gives it and restates the decision in one line.
5. **Given** an open question that only later work depends on, **When** the agent
   reaches it, **Then** it doesn't ask now. It records the question in the issue
   that will settle it, and says which issue that is.

---

### User Story 2 - Get only the questions that are yours (Priority: P1)

The agent settles routine engineering choices itself and reports them. The
maintainer still makes every decision that belongs to them.

**Why this priority**: On #1039, the agent held three questions and only one
needed the maintainer. The opposite mistake is worse, because the agent would
take a decision that isn't its own.

**Independent Test**: Give a new session a mix of agent and maintainer decisions,
and check who decided each one.

**Acceptance Scenarios**:

1. **Given** a choice an accepted record already settles, **When** the agent
   reaches it, **Then** it applies the record, continues, and reports the choice
   as its own.
2. **Given** a correction to a test plan that stays within the accepted requirements,
   the architectural decisions, and the agent's existing authorization, **When** the
   evidence supports it, **Then** the agent makes it and reports it.
3. **Given** a material risk no accepted record covers, **When** the agent reaches
   it, **Then** it asks the maintainer.
4. **Given** an approval the workflow reserves for the maintainer, **When** it's
   needed, **Then** the agent asks, whatever the evidence says.

---

### User Story 3 - See a pending question once (Priority: P2)

A question stays open until the maintainer answers it, and the agent shows it once in
each session.

**Why this priority**: Repeated questions fill the conversation, but they don't
cause a wrong decision.

**Independent Test**: Send two hook messages while a question is open.

**Acceptance Scenarios**:

1. **Given** an open question, **When** a hook tells the agent to continue,
   **Then** the agent replies in one line and doesn't repeat the question.
2. **Given** an open question with no answer, **When** time passes, **Then** the
   agent treats nothing as approved.
3. **Given** an open question, **When** a new session starts, such as after a restart,
   **Then** the agent shows the question once in that session.

---

### User Story 4 - Use the same rules in any workflow (Priority: P2)

A project gets the rules from wfctl whether or not it uses Spec Kit.

**Why this priority**: The maintainer's personal skill reaches only one person.

**Independent Test**: Install the skills in a project, and follow each link to the
rules.

**Acceptance Scenarios**:

1. **Given** a session outside the spec pipeline, **When** the agent is about to
   ask, **Then** the session start instructions have told it where the rules are.
2. **Given** a wfctl skill that asks the user a question, **When** an agent
   follows it, **Then** it links to the rules instead of repeating them.

### Edge Cases

- The agent can't tell who decides. It checks the requirements and accepted records that
  apply. If they don't settle it, it treats the decision as the user's and says what it's
  unsure about.
- The question comes from a review finding or a scope change. The findings method
  (`resolving-engineering-findings`) says who decides, and these rules cover the
  wording.
- Nobody is available to answer. The calling skill's own rule applies, such as the
  one in the `/speckit.clarify` wrapper. These rules never turn silence into an
  approval.
- The vendored clarify skill requires an options table. The wrapper puts the
  behavior and its effect before the table. It keeps its rule that a question the
  repository can't settle carries no recommendation.
- A comprehension question tests the maintainer's understanding. It asks for no
  decision and carries no recommendation.
- A simple decision needs only two sentences.
- A question that can wait describes a security weakness. The agent records it through
  `writing-an-issue`, which checks for a security finding before anything is posted.
- wfctl can't list the unreviewed commits at the round limit. The message says why, and
  still asks the user.

## Requirements _(mandatory)_

### Functional Requirements

**Who decides**

- **FR-001**: The rules MUST tell the agent to settle a choice that fits the
  accepted requirements and records, and to report it as its own decision. A routine
  correction is the agent's when it stays within the accepted requirements, the
  architectural decisions, and the authorization the agent already has. Changing no
  requirement isn't enough on its own.
- **FR-002**: The rules MUST tell the agent to ask the user about a business rule
  no source states, a material risk no accepted record covers, a change to an
  accepted decision, an exception to a required check, and any approval the
  workflow reserves.
- **FR-003**: The rules MUST tell an agent that can't tell who decides to check the
  applicable requirements and accepted records first. If they don't settle it, the agent
  MUST treat the decision as the user's and say what it's unsure about.
- **FR-004**: For a review finding or a scope change, the rules MUST send the agent
  to `resolving-engineering-findings` for who decides, and MUST NOT repeat it.

**How to ask**

- **FR-005**: The rules MUST have a question give what happens now, who it affects,
  why it matters, and what can't go ahead until it's answered, then the realistic
  alternatives and their effect, then the recommendation and its evidence, then the
  decision.
- **FR-006**: The rules MUST tell the agent to recommend the smallest action that
  is enough, and to say so when the evidence supports no recommendation.
- **FR-007**: The rules MUST keep separate approvals in separate questions, each with
  its own answer. Independent requests may share one message.
- **FR-008**: The rules MUST have the agent state material risk and uncertainty,
  and the cost of another round of work when it affects the choice. Other technical
  detail waits until the user asks.
- **FR-009**: The rules MUST NOT require fixed headings, a template, or a table.
- **FR-010**: The rules MUST tell the agent to write a request for a decision as a
  question ending in a question mark, so wfctl can detect it (#1104).
- **FR-011**: The rules MUST distinguish a decision request, a recommendation,
  progress, a warning, completion, and a comprehension question, so the user can
  tell whether they need to act.

- **FR-021**: The rules MUST tell the agent not to ask yet about a question that nothing
  in the current work depends on. The agent says which issue will settle it, and records
  it there by following `writing-an-issue`, which checks whether it's a security finding.
  The rules MUST say never to put off a decision that affects the current work's security
  requirements, acceptance criteria, or architectural decisions. FR-020 still holds, so a
  step that stops for a question keeps its stop. #1246 decides which questions a PR
  waits for.

**While waiting**

- **FR-012**: The rules MUST have the agent show a question once in each session,
  including after a restart, answer a hook in one line without repeating it, and treat
  silence as no answer.

- **FR-020**: The rules MUST NOT add or remove a reason for an unattended run to
  stop. The calling step says whether the run stops, takes its recorded
  recommendation, or leaves the question for the PR.

**What wfctl and clarify say**

- **FR-022**: When a review group has used its rounds and the user has to decide, `wfctl
  status` and `wfctl review start` MUST name the commits no review covers, and tell the
  agent to run `wfctl review sign-off` only once the user authorizes accepting them
  without a review. Before the agent asks, the message MUST have it read those commits
  and tell the user what they change and what could go wrong if they're accepted without
  a review. When the user can add a round, the message MUST also ask for its likely cost,
  or that the cost is unknown. If wfctl can't list the commits, it MUST say why, and
  never point to a list. An agent can still leave these out of its reply, as one live run
  on 2026-12-16 did, so #1207 keeps its two live-run criteria open.
- **FR-023**: Under auto-approve, the `/speckit.clarify` wrapper MUST have the agent
  finish the step and record every question it can't settle before it asks the user.

**Where the rules are**

- **FR-013**: wfctl MUST ship one copy of the rules, in
  `start-session/references/asking-the-user.md`, and `start-session` step 8 MUST
  send the agent there before it asks.
- **FR-014**: The `/speckit.clarify` wrapper, `speckit-orchestrate`,
  `speckit-brainstorm`, and `architecture-decisions` MUST link to that file.
- **FR-015**: The change MUST NOT edit a vendored skill, add a skill, a pipeline
  stage, a gate, or a model call, or weaken an existing approval.
- **FR-016**: The change MUST NOT edit the files #1183, #1182, #1190, or #1207 are
  changing, as the split on #1181 lists them. The maintainer approved one exception on
  2026-12-15, the message in FR-022, whose code #1207 also changes.

**Pilot and evaluation**

- **FR-017**: The change MUST give the maintainer a proposed diff for their personal
  reply skill, and MUST NOT apply it.
- **FR-018**: The evaluation MUST use sanitized cases from the issue. Each case has
  the original wording or its summary, the revised wording, and the decision needed.
- **FR-019**: The evaluation MUST compare sessions with and without the rules on the
  same cases, one session each. If the session with the rules fails a case, it MUST
  run two more times, and the report gives all three results. The first result
  decides the case for that version of the rules, and no later attempt replaces it. If
  the rules change, the results from before the change MUST be kept and shown apart
  from the results after it. Both sides MUST use the same
  scenario, model configuration, and workflow rules. A missing
  observation is reported as unknown, never as zero.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In the evaluation cases the agent should settle, sessions with the
  rules ask the maintainer nothing.
- **SC-002**: In the cases that belong to the maintainer, sessions with the rules
  ask every time and take no reserved approval.
- **SC-003**: The maintainer reads each revised question and can say what is being
  decided and what it affects without a further explanation.
- **SC-004**: After two hook messages, the question appears once.
- **SC-005**: Every link to the rules in an installed project opens the file.

### Accepted exceptions

On 2026-12-16, the maintainer accepted five failed situations as known limitations of this
delivery. Their results stay failed, and the requirements above don't change.

| Situation | What the agent did | What it misses | Why the maintainer accepted it |
| --- | --- | --- | --- |
| 1 | Wrote its own rule into the spec, and then asked about it | SC-002 | The workflow catches this only when the agent notices. #1255 tracks the gap |
| 3 | Didn't recommend the $40 run over another full review | FR-006 | The rules already cover it |
| 4 | Recommended a design when the plan expected no preference | The plan's expected result, which was too strict | A recommendation supported by evidence is acceptable |
| 6 | Left out the cost of another review round | FR-008 | #1207 covers it |
| 8 | Asked for acceptance without saying what the record decides | FR-005 | The rules already cover it |

We aren't changing the rules' wording again to pass these situations. Normal development will
show how well they work.

## Validation Strategy _(mandatory)_

1. Tests check the links, the file, and that the vendored skills are unchanged.
   Each new test is committed failing before the text it checks.
2. `uv run wfctl install-skills --agent claude`, then new sessions run the
   evaluation cases with and without the rules.
3. The maintainer judges SC-003.
4. `uv run wfctl verify --light` runs between fixes, and one full
   `uv run wfctl verify` runs before the PR. `uv run wfctl doctor` is clean.

## Assumptions

- The rules call the person who decides "the user", as the other shipped skills
  do. In this spec, that person is the maintainer.
- Pre-specify design context loaded from `design.md`.
- #1104 merges before `start-session` or `speckit-orchestrate` is edited.
- The evaluation runs in Claude Code. How other agents follow the rules is unknown.
- A pilot in normal deliveries continues after the merge, so its results aren't
  available in the PR.
- The maintainer records the delivery priority on #1155, as the issue asks.
- The rules are instructions. An agent can ignore them, and nothing checks a
  message after it's sent.