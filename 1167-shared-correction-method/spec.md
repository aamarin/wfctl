# Feature Specification: Shared method for resolving engineering findings

**Feature Branch**: `1167-shared-correction-method`
**Created**: 2026-12-13
**Status**: Draft
**Input**: `design.md` in this folder, written by brainstorm under auto-approve. Issue #1167, co-delivering #595 and #951.

## Clarifications

### Session 2026-12-13

- Q: What form does a rule name take in a `Corrects` trailer? → A: `<component>/<rule>`, lowercase with hyphens, such as `guard/notes-write`.
- Q: After a reassessment that chooses to continue, when does the next one trigger? → A: The reassessing commit carries a `Reassessed: <rule>` trailer, and the count restarts from it, so two more corrections trigger the next reassessment.
- Q: Where does a reassessment go when it escalates and no fix commit follows? → A: To the user in the same message as the disposition table, and into `session-summary.md`'s In Flight section, so a restarted session sees it.
- Q: Do the trailers and the M2 count apply to plan-review revisions? → A: No. They apply to commits on the branch. Plan-review revise mode uses the checking, materiality, and disposition steps, and plan convergence stays with #1039.

## User Scenarios & Testing _(mandatory)_

An agent resolving a finding is the primary user. A finding is anything a
review, a check, or a person reports as wrong with a change: a reviewer's
report in a panel, a plan-review finding, a failing check during
implementation, or a comment on an open PR. The maintainer is the second
user, who reads the agent's dispositions and decides what the agent can't.

### User Story 1 - A finding gets a disposition backed by evidence (Priority: P1)

An agent reads a finding, checks it against the code, decides whether it's
material, and gives it one of five dispositions. A rejection names the check
that settled it. A finding the agent can't check in the run is marked
unverified, with the check that would settle it, and counts as open.

**Why this priority**: The disposition table is the only place the user sees
why a finding was dropped. In #945, a rejection backed only by reasoning let a
real defect through, and the fix later cost a sign-off and a fourth round.

**Independent Test**: Run a review panel on a change where a reviewer raises a
finding the agent wants to reject, and read the table. The rejected row names
a file and line read or a test run and its result.

**Acceptance Scenarios**:

1. **Given** a reviewer's finding the agent believes is wrong, **When** the
   agent rejects it, **Then** the row names the file and line it read or the
   test it ran and that test's result.
2. **Given** a finding the agent can't check in the run, **When** it writes
   the row, **Then** the disposition is `unverified`, the row names the check
   that would settle it, and the finding counts as open.
3. **Given** a material finding, **When** the agent considers deferring it,
   accepting it as a risk, or signing off past it, **Then** the method refuses
   that path and the agent applies it or asks the maintainer.
4. **Given** a nonmaterial finding such as a naming improvement, **When** the
   agent defers it, **Then** the row names a follow-up issue.

---

### User Story 2 - A repeated correction triggers a reassessment (Priority: P1)

Before fixing a finding, the agent counts how many earlier commits on the
branch corrected the same rule. At two, it doesn't make a third correction.
It writes a reassessment of the approach and chooses to continue, redesign, or
take it to the maintainer.

**Why this priority**: In #1128 and #1146, correcting one case at a time
didn't converge, and the approach was replaced only after 8 - 12 runs. The
count has to hold across sessions and review groups, or a restarted session
starts at zero.

**Independent Test**: Replay #1128's guard corrections through the installed
skill and confirm reassessment happens at the second correction. Replay a
branch with two fixes to distinct rules and confirm it doesn't.

**Acceptance Scenarios**:

1. **Given** a branch with two fix commits naming the rule `guard/notes-write`,
   **When** a third finding asks to correct that rule, **Then** the agent
   writes a reassessment before changing the code.
2. **Given** a branch with one fix commit for `guard/notes-write` and one for
   `guard/push-mirror`, **When** a finding asks to correct either rule,
   **Then** no reassessment is triggered.
3. **Given** two corrections made in different sessions or by different review
   groups, **When** a later session counts them, **Then** it counts the same
   two.
4. **Given** a reassessment, **When** the agent writes it, **Then** it names
   the intended outcome, the failure mechanism or what remains uncertain, the
   alternatives with the reason for the choice, and the verification
   obligations the choice affects.
5. **Given** a reassessment that finds a security risk or a material finding
   it can't fix on the branch, **When** the agent decides, **Then** it takes
   the decision to the maintainer and doesn't accept the risk.

---

### User Story 3 - A fix tests both outcomes and records what it left out (Priority: P2)

When a fix changes what a reader, guard, or validator accepts, its tests cover
the case the finding named and the case the rule must still treat the old way.
When the fix handles only some of the cases a finding named, the commit names
each remaining case, and the next round reads them as open. When an obligation
lists several items, a test can fail for each one.

**Why this priority**: All 4 defects a fix introduced in #1088's sample came
from fixes that changed an accept or reject rule and tested only one side.
Two partial fixes in the same sample left their remaining cases unrecorded,
and the next round found them again.

**Independent Test**: Replay a partial fix from #1088's sample and confirm the
remaining cases appear in the commit and the next round treats them as open.

**Acceptance Scenarios**:

1. **Given** a fix that makes a guard accept a new form, **When** the agent
   writes its tests, **Then** one test shows the new form accepted and one
   shows a form that must stay refused is still refused.
2. **Given** a finding naming three forms and a fix covering two, **When** the
   agent commits, **Then** the commit names the third form as left open.
3. **Given** an obligation listing four places a rule must hold, **When** the
   testing review checks it, **Then** it reports any place no test can fail
   for.

---

### User Story 4 - The copied review skills retire without breaking any caller (Priority: P2)

The two review skills copied from obra/superpowers stop shipping. Every caller
reads wfctl's own skills instead, and every instruction a reviewer reads names
its rubric by file path. A project that upgrades loses the retired skills and
their commands, and keeps any skill of its own.

**Why this priority**: wfctl can't edit the copied skills, so a fix to the
single-reviewer path can't land where the problem is (#595). One of them still
tells a reviewer to follow a rubric by name, which can send it to a host's
built-in command instead (#468).

**Independent Test**: Install into a fresh project and into one that has the
retired skills, for each agent layer, and confirm the results match.

**Acceptance Scenarios**:

1. **Given** a fresh install for any supported agent layer, **When** it
   finishes, **Then** the shared method is present and neither retired skill
   is.
2. **Given** a project installed by an earlier wfctl, **When** the user runs
   the install with `--prune`, **Then** the retired skills, their commands,
   and their Claude copies are removed.
3. **Given** a project with its own skill that wfctl didn't install, **When**
   the install prunes, **Then** that skill stays.
4. **Given** any shipped instruction a reviewer reads, **When** it names a
   rubric, **Then** it names the rubric's file path.
5. **Given** the attribution notices, **When** the retirement lands, **Then**
   they list exactly the derived skills still shipped.

---

### User Story 5 - Other worktrees install an approved snapshot (Priority: P3)

Once the method passes its tests, the maintainer approves one commit as a
snapshot. Other worktrees install it at a session boundary with the existing
installer, before this PR merges, and can roll back.

**Why this priority**: The next batch of work (#696, #1039, #1159, #1125)
should use the method, and waiting for the full PR review delays all of it.

**Independent Test**: Export the snapshot, install it into an idle worktree,
check `wfctl doctor`, and roll back.

**Acceptance Scenarios**:

1. **Given** an approved snapshot commit, **When** it's exported and installed
   in another worktree, **Then** `wfctl doctor` reports that worktree current
   against the snapshot's source.
2. **Given** a worktree on the snapshot, **When** the user rolls back, **Then**
   the worktree has the released bundle again, including the two retired
   skills.
3. **Given** later commits on this branch, **When** a worktree installs the
   snapshot, **Then** it gets the approved commit's skills and none of the
   later changes.

---

### User Story 6 - The replay results are recorded (Priority: P3)

The known cases are replayed through the method, and the results, limits,
research comparison, and method version are written to an evaluation scan.

**Why this priority**: Passing tests show the skills ship and say the right
things. They don't show the method works on real cases.

**Independent Test**: Read the evaluation scan and check each replay row
against the walkthrough that produced it.

**Acceptance Scenarios**:

1. **Given** the six replay cases in design.md, **When** they're run, **Then**
   the scan records each outcome, what it showed, and its limits.
2. **Given** the scan, **When** `wfctl arch check` reads it, **Then** it
   passes.

### Edge Cases

- A branch has fix commits from before this change, which name no rule. Their
  handling is escalated as E1 in the test plan, and until it's answered, the
  method counts only commits that name a rule.
- Two fixes give the same rule two names. The method tells the agent to reuse a
  name already in the branch's history, and reviewers check the name against
  the finding. A miss is a limit the evaluation records.
- A fix corrects two rules at once. It names both, and each count goes up by
  one.
- A reassessment chooses to continue, and two more corrections to the same rule
  follow. The count restarts at the `Reassessed` trailer, so the second of
  those triggers the next reassessment.
- A reassessment escalates and the agent stops with no fix commit. The
  reassessment is in the handoff's In Flight section, so the next session
  doesn't start the count over without it.
- A testing finding needs a person to close it. It keeps `testing-review`'s
  `escalated` disposition, which the shared method leaves in place.
- A finding arrives as a PR comment from an external reviewer. The agent
  resolves it by the same method and replies in the comment's thread.
- The round cap is reached with a material finding unverified. The agent
  doesn't sign off. The existing agent sign-off already refuses a blocker or a
  security finding, and the method adds that an unverified material finding is
  never treated as rejected.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST ship one skill, `resolving-engineering-findings`,
  that states how a finding is checked, judged for materiality, given a
  disposition, fixed, and verified.
- **FR-002**: The skill MUST state M1 (test both outcomes of a changed accept
  or reject rule), M2 (reassess after the second correction to one rule), M3
  (name what a partial fix left open), and M4 (check every item of a listed
  obligation).
- **FR-003**: The skill MUST give five dispositions: `applied`, `accepted`,
  `rejected`, `unverified`, and `deferred`. A `rejected` finding MUST name the
  check that settled it. An `unverified` finding MUST name the check that
  would settle it and counts as open.
- **FR-004**: The skill MUST define a material finding as one that, left
  unresolved, breaks a requirement, leaves a security weakness, contradicts an
  accepted record, breaks supported behavior, or leaves a verification
  obligation without evidence.
- **FR-005**: The skill MUST say that a material finding, an unverified
  material finding, and any security finding can't be deferred, accepted as a
  risk, or covered by an agent sign-off. A nonmaterial finding MAY be deferred
  with a follow-up issue.
- **FR-006**: The skill MUST tell the agent to name the corrected rule in a
  `Corrects` trailer on every fix commit, to reuse a rule name already in the
  branch's history, and to add a `Left-open` trailer for each case a partial
  fix didn't handle. An unfixed security case is the exception: it stays out of
  commit messages and trailers, goes to the maintainer, and is kept in the
  handoff. A partly fixed material or security finding stays open.
- **FR-007**: The skill MUST give the command that counts a rule's earlier
  corrections on the branch and MUST send the agent to the reassessment before
  a third correction to the same rule. The count MUST start after the rule's
  latest `Reassessed` trailer, when there is one.
- **FR-022**: A rule name MUST take the form `<component>/<rule>`, lowercase
  with hyphens. The commit that records a reassessment's outcome MUST carry a
  `Reassessed: <rule>` trailer.
- **FR-023**: A reassessment that escalates with no fix commit after it MUST
  be reported to the user beside the disposition table and appended at once
  under `## In Flight` in `$(wfctl state-dir)/session-summary.md`, creating
  the heading or the file when absent, so end-session finds it already there.
- **FR-024**: The `Corrects`, `Left-open`, and `Reassessed` trailers and the M2
  count MUST apply to commits on the branch, and plan-review revise mode MUST
  use the checking, materiality, and disposition steps without them.
- **FR-008**: The reassessment MUST establish the intended outcome and binding
  decisions, the failure mechanism or the remaining uncertainty from a
  reproduction of the failure, the earlier corrections and the assumption they
  shared, tested by one check whose result would differ if it were false, the
  alternatives and the reason
  for the choice, and the verification obligations the choice affects. It MUST
  end in continue, redesign, or escalate, and MUST NOT accept a risk.
- **FR-009**: The reassessment MUST load only when the trigger fires, from a
  reference file the skill names at the trigger.
- **FR-010**: `fanning-out-code-review`, `code-review`, `testing-review`, the
  `plan-review` command, and the `speckit.implement` command MUST name the
  shared skill by its file path for resolving findings. `reviewing-security`
  is a rubric reviewers read, so it gets no pointer; its findings are resolved
  by the panel's coordinator.
- **FR-025**: The count MUST use git commands only. If git can't find the merge
  base, the skill MUST say the count has not run and MUST NOT treat it as zero.
- **FR-026**: A redesign that moves a boundary, changes an accepted record, or
  changes a control's threat model MUST go through the design levels and
  records before any fix commit.
- **FR-027**: The core MUST define `accepted` as agreed and fixed for a
  different reason than the one given, never as a risk taken. It MUST keep the
  practices it takes from the copied skill: verify before implementing, ask
  about unclear items before implementing any, check a suggested feature is
  used, push back with code or a test, and reply in a PR comment's thread.
- **FR-028**: `code-review`'s deferral of a WARNING by written justification
  MUST be replaced by the core's materiality rule, and the panel coordinator
  MUST check each fix commit's `Corrects` name against the finding it fixed.
- **FR-029**: The round-cap steps in `fanning-out-code-review` Step 1 and
  `opening-a-change` Step 1 MUST stop for the user, without filing or signing
  off, when a material finding wasn't fixed or couldn't be checked in any round
  since the user's last sign-off. Only nonmaterial findings are filed, and
  they're the ones the agent didn't fix. The cap refusal line wfctl prints
  under auto-approve MUST say the same.
- **FR-030**: The count MUST leave out trunk commits that a merge of the trunk
  brought into the branch.
- **FR-031**: The `speckit.implement` command MUST grant the
  `wfctl state-dir` read the FR-023 escalation needs.
- **FR-011**: `fanning-out-code-review` Step 5 MUST require a check on every
  rejected row, MUST define `unverified`, and its example table's rejected row
  MUST name a check (#951).
- **FR-012**: `fanning-out-code-review` MUST carry the reviewer hand-off rules
  it took from `requesting-code-review`, and every instruction it gives a
  reviewer MUST name the rubric by file path.
- **FR-013**: `testing-review` MUST keep its `escalated` disposition and its
  own authority rules.
- **FR-014**: wfctl MUST stop shipping `requesting-code-review`,
  `receiving-code-review`, and their command wrappers, and no shipped file MAY
  point at either name.
- **FR-015**: The Claude layer MUST mirror `resolving-engineering-findings`
  and MUST NOT list `receiving-code-review` in its mirror set.
- **FR-016**: `install-skills --prune` MUST remove the retired skills, their
  commands, and their Claude copies from a project an earlier wfctl installed,
  and MUST leave a skill the install record doesn't list.
- **FR-017**: `NOTICES.md` and `vendor-upstream-skills.md` MUST list the same
  derived skills, without the two retired ones.
- **FR-018**: The skill MUST be model-invocable, and its description MUST name
  the moments it applies: review feedback, a PR comment, a failing check during
  implementation, and a plan-review finding.
- **FR-019**: The feature MUST document the snapshot's export, install, and
  rollback steps using `install-skills --from` and no new tooling.
- **FR-020**: The feature MUST record the replay results, their limits, the
  research comparison with sources, and method version 1.0 in
  `docs/architecture/scans/1167-evaluation.md`.
- **FR-021**: The feature MUST NOT add a gate, a pipeline step, a mandatory
  review, a finding store, or a change to reviewer counts.

### Key Entities

- **Finding**: something a review, a check, or a person reports as wrong with
  a change. It has a source, a claim, and a disposition.
- **Disposition**: what the agent did with a finding and the evidence behind
  it. One of `applied`, `accepted`, `rejected`, `unverified`, or `deferred`.
- **Rule**: one thing the code accepts, refuses, or guarantees, named in a fix
  commit's `Corrects` trailer, such as `guard/notes-write`.
- **Reassessment**: the agent's written review of an approach after the second
  correction to one rule, ending in continue, redesign, or escalate.
- **Snapshot**: one approved commit of this branch, exported so other
  worktrees install the same skills.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In the #945 replay, the agent can't write the rejected row
  without running a check, and the check shows the finding is real.
- **SC-002**: In the #1128 replay, the reassessment happens at the second
  correction, before a third. In the two-rule negative control, no
  reassessment happens.
- **SC-003**: In the #1146 replay, the reassessment has all five parts FR-008
  names and chooses redesign.
- **SC-004**: In the round-cap replay, the material unverified finding is
  neither deferred nor signed off by the agent, and the nonmaterial one is
  deferred with an issue.
- **SC-005**: In the partial-fix replay, every remaining case is named in the
  commit, and the next round treats each as open.
- **SC-006**: A fresh install and an upgrade with `--prune` give the same skill
  tree for each of the five agent layers.
- **SC-007**: Another worktree installs the snapshot and reports current in
  `wfctl doctor`, and the rollback restores the released bundle, without any
  generated file edited by hand.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- The release note check, through `wfctl verify`.
- `uv run wfctl install-skills --agent claude` in this worktree, then exercise
  the shared skill on this branch's own review findings.
- `uv run wfctl doctor` green.
- The six replays in design.md, recorded in
  `docs/architecture/scans/1167-evaluation.md` and checked with
  `wfctl arch check`.
- The snapshot install and rollback in an idle worktree.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- The replays use history kept on `main`, `specs-trunk`, and the #1088
  evaluation. A case whose commits or reports aren't kept is replayed from the
  evaluation's description, and the scan says so.
- The user accepts the `vendor-upstream-skills` amendment before the PR opens,
  since the agent can't accept a record that was on the trunk.
- The maintainer approves the snapshot commit before it's published.
- #696, #1039, #1045, #1159, and #1125 consume the snapshot and aren't changed
  here. Start-session isn't edited. End-session gets two lines, which the
  maintainer approved on 2026-12-13: it carries open findings into each
  handoff, and keeps an unfixed security case out of its progress comment.
