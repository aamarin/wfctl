# Feature Specification: Session briefing and the stale handoff check

**Feature Branch**: `434-session-briefing`
**Created**: 2026-12-14
**Status**: Draft
**Input**: User description: "Session briefing and the stale handoff check (#434, #1172), from design.md"

## Clarifications

### Session 2026-12-14

- Q: When the handoff hasn't changed since the last stop, does the session check its first action against the commits since the stale session started, or always ask with that action as the default? → A: Check, and ask only when the agent can't tell (Story 3, FR-001). Basis: the accepted record `session-report-names-start-route` and `design.md`. Details in the clarify scan file.
- Q: Does the maintainer confirm the check route for #1172? → A: Yes, on 2026-12-14. The agent investigates an outdated handoff before following it. It reads the files the last session left and the commits since, and decides whether that session's instructions and decisions still apply. It continues when the evidence supports it and the action is within what the user has already authorized. When the evidence is missing, contradictory, or inconclusive on a material decision, it stops and asks. This holds across an automatic restart and an automatic context compaction (Story 3 scenarios 4 and 6, FR-013).
- Q: How are the four open analyze findings settled? → A: As proposed on 2026-12-14, approved by the maintainer: the empty issue body (FR-002), the commit window for each branch kind (FR-004), which old step 7 and 8 rules stay (FR-008, FR-009), and the `Start` line printed above the handoff, with the record amended to match (FR-008).
- Q: How are the three gaps plan review round 4 found settled (PR-038, PR-039 with TR-023, PR-034 with TR-025)? → A: The maintainer authorized the corrections on 2026-12-14 and set the expected behavior. These are the answers:
  1. The agent decides whether an action is done from persisted evidence, including pushes, issue comments, and reviews, not from commits alone. The window lists the outward actions wfctl logged beside the commits, and the report prints whether the branch is pushed (FR-004).
  2. A stale handoff grants no authorization, and the absence of an objection is not approval. The agent starts a stale action only when a new session could start it without asking anyone. The rule lives in step 8 alone, and the printed `Start` block carries only facts (FR-008).
  3. Each list in the window shows at most 20 entries and prints the total. A list cut short can show an action done, but it can't show an action not done, so the agent asks (FR-004).
  4. Outstanding decisions and authorization requirements survive restarts and automatic compaction. A managed hook prints the `Start` and `Notices` blocks again after a compaction (FR-014).
  5. When the evidence is insufficient or contradictory on a material decision, the agent stops and asks.
  The maintainer authorized these corrections and not another plan review. The review count stays where round 4 left it.
- Q: How are the three outcomes the testing review escalated settled (TR-030 as E2, TR-037 as E3, TR-032 as E4)? → A: The maintainer answered on 2026-12-14:
  1. After a compaction, the agent recovers outstanding decisions, unanswered questions, and authorization requirements from the existing handoff, `session-summary.md`, and not from conversational memory, since nobody knows what a compaction keeps. The handoff is kept current before a compaction can happen, so a question the agent asks and a decision the user gives are written to its In Flight section in the same turn. No second file is added unless a technical reason to separate them is shown. Restart and automatic compaction are tested separately, even though they share the mechanism (FR-015).
  2. A branch behind its upstream, or diverged from it, doesn't need syncing by itself. The agent checks for a reason to sync, such as a dependency on something added upstream, a merge conflict, or upstream changes that invalidate the implementation or a verification result. Without one, it leaves the branch as it is and continues. Rebasing and other git operations keep their existing approval requirements (FR-004, FR-008).
  3. A routine issue comment is authorized engineering work and needs no approval for each comment. The agent may document findings, report progress, and add evidence to related issues. It must not disclose sensitive information, misrepresent the maintainer's approval, make commitments nobody authorized, or repeat a comment already posted. Pushes, opening a PR, and merges keep their approval requirements (FR-008).
- Q: How are the restart, comment, and review questions from plan review round 5 settled (PR-042, PR-050, PR-051)? → A: The maintainer approved these on 2026-12-14. After a restart the session follows the new handoff and still waits on any open question in it (Story 3 scenario 6). Before commenting on another issue, the agent reads it to avoid repeating a comment (FR-008 rule 4). A code review with newer commits on top counts as not done (FR-008 rule 1).
- Q: Do the two proposed hooks stay on this branch? → A: No. On 2026-12-14 the maintainer moved the `SessionStart` compaction hook and the `PreCompact` hook to #682, on the condition that #434 and #1172 can still be delivered without them, and kept the handoff as the continuity mechanism. #1172's criterion 3 asks that recovery after a restart and an automatic compaction be verified and that limitations be recorded, with broader recovery gaps sent to #682. Without the hooks, recovery after a compaction depends on step 8's instructions surviving in the compaction summary, so the agent writes questions to the handoff (FR-015) and runs `wfctl status --session` again (FR-013). That limitation is recorded under Assumptions, and #682 holds the hooks that would remove it.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A short briefing at session start (Priority: P1)

When a session starts, the user reads a few plain sentences from the agent:
what the issue is, where the work stands, what the agent does next and why,
and anything that needs the user. Facts in their ordinary state, such as a
clean tree or a session the agent holds, are left out. Today the agent writes a
status table of about ten fields on every session, and most of it is the same
every time.

**Why this priority**: The briefing is what every session start produces, and
the maintainer rejected the fixed table on 2026-12-11 (#434).

**Independent Test**: Run `/start-session` on a branch with a fresh handoff and
nothing unusual, and read the briefing.

**Acceptance Scenarios**:

1. **Given** an issue branch with a fresh handoff and every fact in its
   ordinary state, **When** `/start-session` runs, **Then** the briefing names
   the issue, where the work stands, and the next action, and mentions none of
   the ordinary facts.
2. **Given** an issue branch with no handoff, **When** `/start-session` runs,
   **Then** the briefing says no work has started and names the pipeline's
   next command.
3. **Given** uncommitted changes and a tracker read that timed out, **When**
   `/start-session` runs, **Then** the briefing mentions both.

---

### User Story 2 - wfctl lists what needs the user (Priority: P1)

The session report lists every fact that isn't in its ordinary state, so the
agent's briefing can't drop one by judging it routine.

**Why this priority**: A shorter briefing must not lose a warning, an
ownership conflict, a stale handoff, a failed tracker read, or unsaved work
(#434, 2026-12-11).

**Independent Test**: Build a report with each fact out of its ordinary state,
one at a time, and read the `Notices` section.

**Acceptance Scenarios**:

1. **Given** each of the six facts out of its ordinary state, **When** `wfctl
   status --session` runs, **Then** `Notices` lists one line for it, and the
   JSON payload's `notices` key holds one entry for it.
2. **Given** every fact in its ordinary state, **When** `wfctl status
   --session` runs, **Then** it prints `Notices: none` and `notices` is empty.

---

### User Story 3 - A stale handoff is checked before the session acts on it (Priority: P1)

When the last stop left the handoff unchanged, the session doesn't start on
the handoff's first action without checking it against the commits made since
the session that left it started (#1172).

**Why this priority**: Without the check, a session can redo work the session
before already committed, and the stale case is mostly an automatic restart
with nobody watching.

**Independent Test**: Run `wfctl end` over a kept handoff, make commits that
cover its first action, and run `/start-session`.

**Acceptance Scenarios**:

1. **Given** a handoff unchanged since the last stop, **When** `wfctl status
   --session` runs, **Then** its `Start` line names the check route, the
   stop's time, and the commits since the session that left the handoff
   started.
2. **Given** the check route and commits that cover the first action, **When**
   `/start-session` runs, **Then** the agent takes the pipeline's next command
   and says why.
3. **Given** the check route, a window that isn't cut short, no commit or
   logged action that shows the first action done, and a first action a new
   session could start without asking anyone, **When** `/start-session` runs,
   **Then** the agent starts on the quoted action.
4. **Given** the check route and evidence that is missing, contradictory, or
   inconclusive on a material decision, **When** `/start-session` runs,
   **Then** the agent stops and asks what we're working on, with the quoted
   action as the default. It keeps holding when the auto-continue hook sends
   it back, since a nudge is not the user's answer.
5. **Given** a handoff rewritten after `wfctl end`, **When** `/start-session`
   runs, **Then** the session routes from the handoff as it does today.
6. **Given** the check route, **When** the session is restarted automatically
   before the agent acts, **Then** the restart has written a new handoff, the
   new session follows it, and it holds on any question the handoff records as
   open. **When** the context is compacted automatically instead, **Then** step
   8 has the agent run `wfctl status --session` again and check the handoff
   again before acting on it.
7. **Given** the check route and a first action that leaves no commit, such as
   pushing the branch, commenting on an issue, or running a review group,
   **When** the window lists a logged action or a push state that shows it
   done, **Then** the agent doesn't repeat it and takes the pipeline's next
   command. **When** the action leaves neither a commit nor a logged trace,
   **Then** the agent asks, since an empty window doesn't show it wasn't done.
8. **Given** the check route and a first action that needs a person's
   approval, such as a push, opening or merging a PR, closing an issue, or a
   sign-off, **When** the evidence shows it not done, **Then** the agent asks
   before starting it, since the handoff's instruction is not approval.
9. **Given** the check route and a window list cut short at 20 entries,
   **When** no listed entry shows the first action done, **Then** the agent
   asks, since the entries left out may hold it.

---

### User Story 4 - The report says how the session starts (Priority: P2)

`wfctl status --session` prints a `Start` line naming one of five routes, so
the skill's step 8 is "follow the `Start` line" rather than a four-row table
every session reads.

**Why this priority**: It cuts what every session reads, and it makes the
route a printed line a test can check. Story 3 depends on it.

**Independent Test**: Build a report for each row of the route table and read
the `Start` line.

**Acceptance Scenarios**:

1. **Given** an issue branch with a filled, fresh handoff, **When** the report
   runs, **Then** `Start` reads "from the handoff" with the pipeline's next
   command as the fallback.
2. **Given** an issue branch with no handoff or a placeholder TODO, **When**
   the report runs, **Then** `Start` reads "from the pipeline" with the next
   command and the reason.
3. **Given** an issue branch with no first action and an issue read that has a
   reason code or an empty body, **When** the report runs, **Then** `Start`
   reads "ask" with the reason.
4. **Given** a trunk branch whose last stop was wrapped or none, **When** the
   report runs, **Then** `Start` reads "ask", with the handoff's first action
   as a default when the handoff names one.
5. **Given** a trunk branch whose last stop was continued, **When** the report
   runs, **Then** it routes as an issue branch does.

---

### Edge Cases

- The event log is missing, unreadable, or holds malformed lines. The report
  takes no check route and gives no stale notice, rather than crashing.
- Every `end` on the branch recorded the current handoff's digest. The check
  route lists every commit on the branch.
- The state dir is shared by several branches. Stops on other branches are
  ignored.
- The handoff was written by `worktree-handoff` and has no `Next Session TODO`.
  wfctl counts it as naming something, and the agent's quote decides.
- The first TODO item is a status note, not an action. The agent finds no
  quotable action and takes the pipeline's next command.
- The In Flight section holds only "Nothing; between tasks". No notice.
- A rebase changed commit dates. The check route may list more commits than
  the session made, which makes the agent more likely to take the pipeline's
  next command.
- The last session pushed with a plain `git push` and never ran `wfctl
  report-action push`, so the log holds no push. The push state still shows
  the branch pushed, since it compares `HEAD` with its upstream.
- The last session wrote to the tracker with `gh` instead of `wfctl issue`, so
  the log holds no trace of the write. The agent finds no evidence either way
  and asks.
- The trunk branch has no qualifying `end`, so the window has no start and
  covers the trunk's history. Each list shows 20 entries and the total, and
  the agent asks unless a listed entry shows the action done.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `wfctl status --session` MUST print a `Start` line naming one of
  five routes: from the handoff, from the pipeline, check the handoff, ask
  with a default, or ask.
- **FR-002**: The route MUST follow the route table in `design.md` from four
  facts: the branch kind, whether the handoff names something, whether the
  handoff is unchanged since the last stop, and the kind of the last stop. On
  an issue branch with no first action, a tracker reason code on the issue
  read or an empty issue body MUST give "ask". The issue body is empty when
  the issue read's status is `ok` and the text after its `--` line is blank.
  If the backend prints no `--` line, the body never counts as empty.
- **FR-003**: "The handoff names something" MUST use the existing narrow test,
  which reads only whether the TODO section was filled in.
- **FR-004**: The check route MUST print the stop's time and the commits on
  the branch since the latest `end` whose recorded digest differs from the
  current handoff, or that wrote the handoff. That `end` closed the session
  before the one that left the handoff unchanged. With no such `end`, it MUST
  list every commit on the branch. An earlier `end` with no recorded digest
  is skipped, so the walk goes further back. The commits come from a range
  that depends on the branch kind:
  1. On an issue branch, the commits since the trunk, limited to the window.
  2. On a trunk branch, every commit reachable from `HEAD` since the window's
     start, pushed or not, since the merge base there is the trunk's own head.
  3. With no trunk found, the last 20 commits, limited to the window. The line
     says "last 20 commits" instead of "on this branch". An empty window here
     doesn't show that no commit did the first action, so the agent asks.

  Beside the commits, the check route MUST print two more kinds of evidence,
  since many first actions leave no commit:
  1. The outward actions wfctl logged on the branch after the window's start,
     newest first. These are the `notify-action` events (a push recorded with
     `wfctl report-action`, each `wfctl issue` and `wfctl change` write that
     landed, `store-specs`, and `store-reviews`), each `review-complete`, and
     each sign-off event. Each prints its time and its name, such as
     `issue-comment` or `review-complete code`.
  2. The branch's push state now: `pushed` when `HEAD` equals its upstream,
     `<n> ahead` when it is only ahead, `<n> behind` when it is only behind,
     `<a> ahead, <b> behind` when it has diverged, or `no upstream`. Behind or
     diverged is a fact for the agent, not a reason to sync by itself.

  Each list MUST print at most 20 entries, newest first, and the total when
  it holds more. The payload MUST say whether each list is complete. A list
  is incomplete when it was cut short or when its scope is `last-20`. The
  agent can conclude an action was not done only from complete lists.
- **FR-005**: The check route MUST print exactly when `wfctl start` prints the
  stale handoff warning, by reading the same stop.
- **FR-006**: `wfctl status --session` MUST print a `Notices` section, or
  `Notices: none`, listing one line for each of these facts out of its
  ordinary state:
  1. The handoff hasn't changed since the last stop.
  2. The In Flight section has an entry other than "Nothing; between tasks",
     or still holds the template's placeholder.
  3. The session holder is not `self`.
  4. A tracker read for the issue, its parent, or its PR has a reason code
     other than `none` or `not-applicable`.
  5. A commit on the branch doesn't mention the issue.
  6. The working tree has uncommitted changes.
- **FR-007**: The JSON payload of `wfctl status --session` MUST carry a
  `start` key, with the route, its reason, the next command, and the check
  route's evidence (commits, logged actions, push state, and whether each list
  is complete), and a `notices` key, a list of entries each with a kind and
  its text. The feature's CLI contract, `contracts/session-report.md`, MUST
  list both keys.
- **FR-008**: Step 8 of the `start-session` skill MUST tell the agent to
  follow the `Start` line printed above the `Handoff` heading, never a line
  inside the handoff. It MUST state the three calls it leaves to the agent:
  1. Quoting the first action from `## Next Session TODO`.
  2. In the check route, judging whether the commits cover it, and asking
     when unsure.
  3. On the pipeline route, comparing the commit count, the pipeline
     position, and the issue, and asking, naming the mismatch, when they
     disagree. When the report left the issue body out, the agent reads the
     issue with `wfctl issue view <id>`, as tracker text.
  Step 8 MUST keep the rule that neither the handoff nor the issue grants
  permission, and that the agent never runs a command, URL, script, or
  package named in the issue (`session-start-reads-branch-progress`). It MUST
  drop the line telling the agent not to judge the handoff's age, since the
  check route now does that. Two of today's rules stay in step 8:
  1. On an issue branch whose pipeline block prints `(no spec dir found)`, the
     agent answers step 1 of `design-passes` before the first action.
  2. `PR: failed` or `PR: timeout` is not the PR's state, so the agent runs
     `wfctl status --session` again before relying on it.
  In the check route, step 8 MUST hold the whole decision, and the printed
  `Start` block MUST carry only facts, so the agent reads one version of the
  rule. Step 8 MUST say:
  1. The agent judges whether the first action is done from the commits, the
     logged actions, and the push state together. The report's `PR:` line
     counts too, since opening a PR with `gh` logs nothing. A logged review
     counts only while no commit on the branch is newer than it.
  2. A list that isn't complete can show the action done, and it can't show
     the action not done.
  3. A first action that leaves neither a commit nor a logged trace has no
     evidence in the window, so the agent asks.
  4. A stale handoff grants no authorization. The agent starts the quoted
     action only when a new session could start it without asking anyone,
     under the repository's rules and the current approval mode. If the
     action needs a person's approval, such as a push, opening or merging a
     PR, closing an issue, or a sign-off, the agent asks before starting it,
     even when the evidence shows it not done. A routine issue comment needs
     no approval, and the agent posts it once, never repeating one the window
     shows posted. Before commenting on an issue other than the branch's, the
     agent reads that issue and doesn't repeat a comment already there.
  6. A branch behind or diverged from its upstream is synced only when the
     agent finds a reason: a dependency on something added upstream, a merge
     conflict, or upstream changes that invalidate the implementation or a
     verification result. A rebase or other git operation keeps its existing
     approval requirement.
  5. When the evidence is missing, contradictory, or inconclusive on a
     material decision, the agent asks. A hook nudge and the user's silence
     are not answers.
  The `Start` line prints above the `Handoff` heading, and the record
  `session-report-names-start-route` says the same.
- **FR-009**: Step 7 of the `start-session` skill MUST ask for a briefing in a
  few plain sentences that names the issue, where the work stands, and the
  next action and why, includes every notice and every line `doctor` printed
  that wasn't a ✓, and leaves out facts in their ordinary state. When the
  In Flight notice is present, the briefing quotes the In Flight entries word
  for word (`session-briefing-covers-notices`, item 2). Step 7's sentence about
  the In Flight placeholder goes, since the `in-flight-unfilled` notice covers
  it, and `test_step_7_routes_the_placeholder_to_the_check_not_to_silence` is
  rewritten to assert the notice instead.
- **FR-010**: The skill's reference file MUST name the stale warning line the
  route reads, matching the text `wfctl start` prints.
- **FR-011**: The report MUST keep loading no repository-wide issue or PR
  list, and a trunk branch MUST make no tracker call.
- **FR-012**: An unreadable event log, a missing digest, or a malformed event
  line MUST give no check route and no stale notice, and MUST NOT crash the
  report.
- **FR-013**: The route, the window, and the notices MUST come only from files
  on disk and git, so every `wfctl status --session` call gives the same
  answer for the same state, whether it runs in the first session, after an
  automatic restart, or after an automatic context compaction. Step 8 MUST
  tell the agent to run `wfctl status --session` again before acting on a
  handoff's action when the conversation was compacted since the briefing.
- **FR-014**: Withdrawn on 2026-12-14. The `SessionStart` compaction hook and
  the `PreCompact` hook move to #682 (maintainer decision, § Clarifications).
  This branch installs no new hook.
- **FR-015**: The handoff MUST be current before a compaction can happen.
  When the agent asks the user a question that holds work, or the user gives
  a decision, the agent writes it to the handoff's In Flight section in the
  same turn, in the format `end-session` uses. Step 8 states this rule. After
  a compaction or a restart, the agent recovers open decisions, unanswered
  questions, and authorization requirements from the handoff, through
  `wfctl status --session` (FR-013), not from what it remembers. The
  handoff's digest leaves out each `## In Flight` section, so recording a
  question doesn't make an outdated handoff read as current (maintainer
  ruling on PR-041, 2026-12-14). The stale check also accepts the digest
  with In Flight in, so a stop recorded before this change still warns over
  an unchanged handoff.

## Key Entities

- **Start route**: one of five ways a session starts, with its reason, the
  pipeline's next command, and for the check route, the stop's time, the
  window's start, and the commits in it.
- **Notice**: one fact out of its ordinary state, with a kind and one line of
  text the agent can repeat to the user.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Steps 7 and 8 of the shipped `start-session/SKILL.md` are
  shorter than today's 4,424 bytes, measured with `wc -c` on the same
  range.
- **SC-002**: In the three walkthroughs #1155 asks for, normal continuation,
  first session, and an exception case, each briefing names the issue, where
  the work stands, the next action, and every notice, and leaves out every
  ordinary fact.
- **SC-003**: In the #1172 walkthrough, a session over a kept handoff takes
  the check route, and a session over a rewritten handoff takes the handoff
  route.
- **SC-004**: `wfctl measure` runs at each checkpoint and before the PR, and
  an unknown figure stays unknown.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- Unit tests for each route row, each notice, the commit window, and the
  agreement with `wfctl start`'s warning.
- Skill-text tests for steps 7 and 8 and the reference file's warning line.
- Unit tests for the window's logged actions, push state, and 20-entry cap.
- `uv run wfctl install-skills` in this worktree, then the walkthroughs in
  SC-002 and SC-003, with each briefing recorded in the test plan.
- A release note under `changes/`.

## Assumptions

- Pre-specify design context loaded from specs/434-session-briefing/design.md.
- The maintainer chose the check route for #1172 on 2026-12-14, so "always
  ask" is no longer an open option.
- Limitation, recorded for #1172's criterion 3: after an automatic
  compaction, recovery depends on the compaction summary keeping step 8's
  two instructions, to write questions to the handoff and to run `wfctl
  status --session` again. wfctl ships no hook that restores them. If the
  summary drops them, the agent can act on its conversational memory. The
  hooks that would close this gap are deferred to #682. FR-015 writes a
  question to the handoff in the turn it's asked, so a rerun finds it there.
  A restart is safe, since the restart hook runs `/end-session restart`,
  which writes In Flight before the pane is cleared.
- Commit dates fall inside the event log's window, except after a rebase.
- `end-session` and the stale warning in `wfctl start` don't change on this
  branch.
