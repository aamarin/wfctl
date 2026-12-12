# Feature Specification: Post-code testing review in the review panel

**Feature Branch**: `879-post-code-testing-review`
**Created**: 2026-12-06
**Status**: Draft
**Input**: User description: "Post-code testing review in the review panel (#879). Use design.md in the spec folder as the source."

## Clarifications

### Session 2026-12-06

- Q: Can a testing reviewer run tests in the shared tree? → A: No. It runs no tests or coverage tools. It judges the recorded evidence, and reads verify's recorded result for whether the suite passes at HEAD.
- Q: What severity does a finding get when it leaves an obligation unresolved? → A: `BLOCKER`, whatever the obligation's source. Test-quality findings tied to no obligation keep the `code-review` severities.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The testing reviewer finds what a passing suite hides (Priority: P1)

A change's code and tests are written, and every test passes. The repository
has a testing group in its review panel. When the panel runs, each testing
reviewer reads the test plan, the testing policy, the commits under review, and
the evidence the implementing agent recorded. It then reports every obligation
that no test meets, every assertion too weak to catch the defect it guards
against, and every gap in the changed code that was excluded from testing
without a reason the policy supports.

**Why this priority**: This is the reason the review exists. A green suite
says the tests pass, not that they test what the plan promised, and #879's
acceptance asks for these three findings first.

**Independent Test**: Seed a change in a scratch repository whose suite passes
and whose plan has a missing critical case, a weak assertion, and an
unjustified exclusion. Run the testing group, and check that each defect
appears as an unresolved obligation with a finding.

**Acceptance Scenarios**:

1. **Given** a plan obligation with no test and a passing suite, **When** the
   testing reviewer runs, **Then** its report marks that obligation unresolved
   and carries a finding naming it.
2. **Given** a test that passes but checks only an exit code where the
   obligation expects a message, **When** the testing reviewer runs, **Then**
   it reports the weak assertion as a finding and marks the obligation
   unresolved.
3. **Given** a `Gaps` row that excludes a decision from testing with a reason
   the policy doesn't allow, **When** the testing reviewer runs, **Then** it
   reports the exclusion as a finding.
4. **Given** an obligation whose test failed at a recorded commit before its
   fix and passes at the reviewed head, with an assertion that matches the
   expected outcome, **When** the testing reviewer runs, **Then** it marks the
   obligation verified and names that evidence.
5. **Given** an open `BLOCKER` or `MAJOR` pre-code finding in
   `testing-review.md` whose `About` field names an obligation, **When** the
   testing reviewer runs, **Then** that obligation reads unresolved, and the
   report cites the pre-code finding.
6. **Given** a plan whose planned part changed after the pre-code review, so
   the `Reviewed` line in `Assessment` names an older identity, **When** the
   testing reviewer runs, **Then** it reports that the assessment is stale and
   checks every obligation's selection itself.
7. **Given** a change to a function that an unchanged function reads, with no
   obligation or reason covering the unchanged one, **When** the testing
   reviewer runs, **Then** it reports the missing scenario.

---

### User Story 2 - The report keeps each result distinct and current (Priority: P2)

The maintainer and the agent running the panel read the testing report. Each
obligation has exactly one status: verified, exempted, accepted risk, or
unresolved. The report names the commit it reviewed, the plan's identity, and
the policy it applied. A report from an earlier commit doesn't count toward
the current run.

**Why this priority**: #879 asks that a stale result can't pass for current
adequacy, and that an exemption never reads as a passing test. Without it, a
reader can't tell a checked obligation from a skipped one.

**Independent Test**: Feed the example reports from the skill to the function
`wfctl review check` uses, and check that they count. Then change the
`Reviewed` line to an earlier commit, and check that the report doesn't count.

**Acceptance Scenarios**:

1. **Given** a plan with five obligations, one of them withdrawn, **When** the
   testing reviewer writes its report, **Then** the report has five rows, and
   the withdrawn one shows its reason.
2. **Given** an obligation the policy exempts, **When** the reviewer writes
   its report, **Then** the row reads exempted, not verified, and names the
   policy rule.
3. **Given** an obligation a person accepted as a risk, **When** the reviewer
   writes its report, **Then** the row reads accepted risk and names the
   person and where they accepted it.
4. **Given** a testing report whose `Reviewed` line names an earlier commit
   than the run's head, **When** `wfctl review check` runs, **Then** it
   doesn't count the report.
5. **Given** a fix commit after the testing run, **When** the agent tries to
   open the PR, **Then** the guard refuses until the testing group reviews the
   fix, as it does for every group.

---

### User Story 3 - The coordinator can't dismiss a testing finding alone (Priority: P3)

The agent running the panel reconciles each testing finding. For an
unresolved obligation, it either commits a fix, which the next run reviews, or
escalates the obligation to a person. It rejects a testing finding only by
showing that the obligation is verified or exempted. Under auto-approve, an
escalated obligation goes in the PR body.

**Why this priority**: The agent running the panel usually wrote the change.
Without this rule, it could close a testing finding on its own authority,
which is the invisible exemption #623 rules out.

**Independent Test**: In the scratch repository walkthrough, check the
coordinator's disposition table. Each unresolved obligation is fixed by a
commit or escalated, and no testing finding is rejected without evidence.

**Acceptance Scenarios**:

1. **Given** a testing finding the coordinator can fix, **When** it commits
   the fix, **Then** every group, the testing group included, reviews the new
   commit before the PR opens.
2. **Given** a testing finding the coordinator can't fix, **When** it
   reconciles the finding, **Then** the disposition is `escalated`, the
   plan's obligation reads `escalated` after `/test-planning` runs with the
   finding, and the PR body's testing section names it (FR-020).
3. **Given** a testing finding the coordinator believes is wrong, **When** it
   rejects the finding, **Then** the disposition names the test and commit
   that verify the obligation, or the policy rule that exempts it.
4. **Given** the panel skill's Step 5, **When** a group's skill is
   `testing-review`, **Then** the panel skill sends the coordinator to the
   testing skill's reconciliation section.
5. **Given** auto-approve is on, the round cap is reached, and an obligation is
   still unresolved or escalated, **When** the coordinator reaches the cap,
   **Then** it doesn't run `wfctl review agent-sign-off`, and asks the user
   to sign off with `wfctl review sign-off --head <sha>`.
6. **Given** a surviving mutant that the implementing agent's evidence calls
   equivalent, **When** the testing reviewer can't confirm the equivalence
   from the code, **Then** it reports the survivor as a finding, and the
   coordinator can't reject that finding by citing the agent's claim.

---

### User Story 4 - A repository turns the review on without disturbing anything else (Priority: P4)

A repository maintainer adds a testing group to `wfctl.json`, following the
reference docs. The group runs after `security` and `code`, its reviewer ids
start with `t`, and it uses the same rounds and sign-offs as every group. A
repository that doesn't add the group sees no change, and security and code
review keep their skills and reviewers.

**Why this priority**: The review is opt-in until the pilot in #881 measures
its cost. It's the last story because the panel already supports custom
groups, so this story is mostly documentation and a guard against
regressions.

**Independent Test**: Parse the documented group snippet as a review group,
and check that it lists after `security` and `code` with ids `t1` to `t3`.
Check that the default groups are unchanged without it.

**Acceptance Scenarios**:

1. **Given** the testing group snippet from `docs/reference.md`, **When**
   `wfctl check config` reads it, **Then** it reports no problem.
2. **Given** a repository with the testing group, **When** `wfctl review
   groups` runs, **Then** `testing` lists after `security` and `code`, with
   `testing-review` as its skill.
3. **Given** a repository with no testing group, **When** `wfctl review
   groups` runs, **Then** it lists only `security` and `code`, as before.

---

### Edge Cases

- The spec folder has no `test-plan.md`. The reviewer reports a BLOCKER, and
  doesn't treat the empty plan as nothing to test.
- The plan's `Implementation` section still reads pending. The reviewer marks
  every obligation unresolved, since there's no evidence to judge.
- The plan's `Inputs` rows no longer match their files. The reviewer reports
  that the plan is out of date against its inputs, as a finding.
- A failing-commit claim can only be checked by running the test at an
  earlier commit. The reviewer doesn't check out anything in the shared tree.
  It judges the claim from the recorded failure line and the commit's diff,
  and marks it "not replayed".
- No mutation or exploration evidence exists. The defect-detection section
  says so, and the absence counts as neither a pass nor a failure.
- Two testing reviewers give one obligation different statuses. The
  coordinator treats the disagreement as a finding and verifies it.
- The plan is edited after the testing run with no new commit. The testing
  group stays current, and the report names the plan identity it read. A
  `/test-planning` run for a testing finding may only escalate the named
  obligation (FR-013). An escalation, an exemption claim, an accepted risk,
  and a withdrawal each reach a person through the PR body (FR-020). A
  refinement that rewrites an obligation's expected outcome doesn't, and
  #873's check of the plan identity closes that gap.
- An exemption claim covers a change under `wfctl/agents/`, which the policy
  rules out. The reviewer marks the obligations unresolved and reports the
  claim.
- `testing-review.md` is missing, or `Assessment` is pending or names only a
  `/plan-review` run. The reviewer reports that no pre-code testing review is
  recorded, as a `WARNING`, and checks every obligation's selection itself.
- A supplemental case tests behavior the change adds, and its row says it
  can't fail before the change. The reviewer notes it in the defect-detection
  section for the maintainer. It isn't a finding until #1046 decides whether
  such a case counts as a late case.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The `testing-review` skill MUST have a post-code section that a
  testing reviewer in the review panel follows. #878 creates the skill and its
  pre-code section, and this section reuses its shared parts: inputs, the
  report's frame, evidence identity, and what the reviewer may not do.
- **FR-002**: The post-code section MUST tell the reviewer to read the test
  plan from the folder `wfctl feature-paths` names, the accepted testing
  policy records, the commits in the run's `run.json`, the plan's
  `Implementation` section, and the pre-code review's `testing-review.md` and
  `Assessment` section (FR-022).
- **FR-003**: The reviewer MUST assess four dimensions: requirements and risk
  coverage, plan fulfillment, structural coverage, and defect detection. Each
  dimension MUST have its own section in the report, stating what it checked
  even when it found nothing.
- **FR-004**: The reviewer MUST give every obligation in the plan exactly one
  status: verified, exempted, accepted risk, or unresolved. A withdrawn
  obligation MUST get a row marked `withdrawn` with its reason, which is a row
  marker rather than a fifth status. When the reason doesn't hold, such as an
  obligation "merged into" one that isn't in the plan, the row reads
  unresolved with a finding.
- **FR-005**: An obligation MUST read verified only when a named test shows
  its expected outcome at the reviewed head, and, for a case marked to fail
  before the change, a recorded failure that matches the expected behavior.
  Because the reviewer runs nothing (FR-009), every failing-commit claim is
  marked "not replayed". A not-replayed claim still supports verified when
  the failure line is an assertion about the expected behavior, not a setup
  error such as a missing import, and the commit holds the test as the claim
  says. The plan contract has three forms:
  1. `failed at <commit>`: the commit holds the test without the code that
     makes it pass.
  2. `failed before <commit>`: the commit holds the test and the code
     together.
  3. `failed before <commit>` with a note that the case came after the code:
     the commit holds the code, the test comes from the branch, and the row
     says why the case came late.
- **FR-006**: An obligation MUST read exempted only when an accepted testing
  policy permits the exemption and the change meets its conditions. It MUST
  read accepted risk only when the plan names a person and where they
  accepted it. Every other obligation that isn't verified MUST read
  unresolved.
- **FR-007**: The report MUST carry a `Reviewed` line naming the run's head, a
  `Plan` line with the identity of `test-plan.md` the reviewer read, computed
  the same way the plan computes its inputs, and a `Policy` line naming the
  records it applied.
- **FR-008**: The report MUST keep the finding form and severities the
  `code-review` report uses, and MUST end with a verdict that `wfctl review
  check` counts. A finding that leaves an obligation unresolved MUST be a
  `BLOCKER`, and a test-quality finding tied to no obligation keeps the
  `code-review` severities. The verdict MUST be `Request changes` while any
  obligation is unresolved or any `BLOCKER` or `WARNING` stands.
- **FR-009**: The reviewer MUST NOT edit the plan, the tree, or any file the
  project reads back as evidence, and MUST NOT check out another commit in the
  shared tree. It MUST NOT run tests or coverage tools there. It judges the
  recorded evidence, and reads the suite's result at HEAD from the
  `definition of done` fact in `wfctl status --json`, naming whether that was
  a full or a light pass. When the fact reads `unmet`, the reviewer reports
  one `WARNING` saying no verification is recorded at the head, and judges
  each obligation on its other evidence. It MUST mark every failing-commit
  claim "not replayed" until #880's isolated execution can replay it.
- **FR-010**: The reviewer MUST report a missing `test-plan.md` as a BLOCKER,
  and MUST mark every obligation unresolved when the `Implementation` section
  is still pending.
- **FR-011**: The reviewer MUST report a structural gap whose exclusion
  reason the policy doesn't support, and MUST NOT apply a coverage percentage
  threshold that no accepted policy sets.
- **FR-012**: The reviewer MUST read mutation and exploration evidence from
  #880 when it exists. When none exists, the defect-detection section MUST say
  so, and its absence MUST count as neither a pass nor a failure.
- **FR-013**: The post-code section MUST include reconciliation rules for the
  agent running the panel. An unresolved obligation is resolved by a fix
  commit or an escalation to a person, and `escalated` is a fourth
  disposition in the panel's table, used only for testing findings. To
  escalate, the agent runs `/test-planning` with the finding, which sets the
  obligation's disposition to `escalated` and adds the `Escalations` entry,
  since the plan contract gives those sections to the planning skill. That run
  changes nothing else. It MUST NOT withdraw an obligation or change its
  expected outcome, since either edit would remove the finding's ground with
  no reviewer reading it. `test-planning/SKILL.md` MUST name this run as a
  trigger and say what it may change. On a later run, an obligation the plan
  already marks `escalated` still reads unresolved with its `BLOCKER`, since
  only a person closes it. The coordinator gives that finding `escalated`
  again, citing the existing `Escalations` entry, without another
  `/test-planning` run or a fix commit. A testing finding is rejected only with
  evidence that the obligation is verified or exempted. Only a person accepts
  a risk.
- **FR-019**: The reviewer MUST check the tests the run's commits change,
  remove, or skip. A removed or skipped test, or an expectation changed to
  match new behavior, is a finding unless an obligation in the plan accounts
  for it.
- **FR-020**: `opening-a-change` MUST have the PR body name each obligation
  the plan marks `escalated`, with its `Escalations` entry, and each
  obligation it marks `withdrawn`, with its reason, since the maintainer
  decides on both. They go in the section the template gives to testing, such
  as Test Details in wfctl's own template, and under Additional Context, or
  the template's last section, when it has none. This is plan content, not
  panel output, so the rule that keeps panel findings out of the description
  still holds.
- **FR-014**: `fanning-out-code-review` Step 5 MUST send the coordinator to
  that reconciliation section when a group's skill is `testing-review`.
- **FR-015**: The skill MUST ship examples of a post-code report, including a
  missing critical case, a weak assertion, and an unjustified exclusion, and
  each example MUST count under `wfctl review check`.
- **FR-016**: `docs/reference.md` MUST show how a repository adds a testing
  group, with a snippet that `wfctl check config` accepts. `AGENTS.md`'s
  section on declaring reviewers MUST say in one sentence that a testing
  group exists and point to that snippet.
- **FR-021**: The shipped test-planning references, `plan-contract.md` and
  `implementing-the-plan.md`, MUST stop telling the post-code reviewer to
  check out a commit and run a test. They say the reviewer judges the claim
  without a replay until #880's isolated execution exists.
- **FR-017**: A repository with no testing group MUST see no change in its
  review groups, and the `security` and `code` groups MUST keep their skills,
  reviewers, and order.
- **FR-018**: The change MUST NOT add code, state, pipeline steps, or attempt
  counters to wfctl's Python package. Tests are the exception. Freshness, rounds, and sign-offs MUST stay the
  panel's existing ones.
- **FR-022**: The reviewer MUST read the pre-code review's
  `testing-review.md` and the plan's `Assessment` section. An open pre-code
  finding with priority `BLOCKER` or `MAJOR` whose `About` field names an
  obligation keeps that obligation unresolved, and the report cites the
  finding's ID. The reviewer lists every other open pre-code finding under
  requirements and risk coverage, and it changes no status. A finding with a
  `Decides` field stays with the person it names, whatever its priority. If
  `testing-review.md` is missing, or `Assessment` is pending or carries only
  `/plan-review`'s `Reviewed: plan.md <id>` line, the reviewer reports one
  `WARNING` saying no pre-code testing review is recorded.
- **FR-023**: When `Assessment` carries #878's `Reviewed: test-plan.md
  (planned part) <id>` line, the reviewer MUST compare that identity with the
  planned part's identity at the head, computed the way #878's skill computes
  it. If they differ, it reports one `WARNING` naming both, and checks every
  obligation's selection under requirements and risk coverage rather than
  relying on `Assessment`. This is the post-code side of #912, and it adds no
  check to wfctl.
- **FR-024**: The rubric MUST say how the reviewer judges a surviving mutant
  once #880's evidence lists one. A survivor is a finding unless a test
  added later kills it, the reviewer confirms from the code that the mutant
  is equivalent, or a person accepted it as a risk. The implementing agent's
  equivalence claim doesn't close a survivor on its own, and a coordinator
  can't reject the finding by citing it.
- **FR-025**: The reconciliation section MUST say that an agent sign-off at
  the round cap doesn't resolve a testing obligation. Under auto-approve,
  while an obligation is unresolved or escalated, or a testing finding has a
  `Decides` field, the coordinator doesn't run `wfctl review agent-sign-off`.
  It asks the user to sign off with `wfctl review sign-off --head <sha>`, as
  the stop #1030 adds to `opening-a-change` does for pre-code questions. The
  report keeps statuses and `Decides` in the fixed form
  `contracts/testing-report.md` gives them, so #1059's check can read them.
  This change doesn't build that check.
- **FR-026**: Under requirements and risk coverage, the reviewer MUST report
  behavior in unchanged code that calls or reads what the change modifies,
  when no obligation covers it and the plan gives no reason it's unaffected.
  Once #986 adds that list to the plan, the reviewer checks the list instead
  of building its own.
- **FR-027**: When a check from #961 has recorded its result for a
  failing-commit claim, the reviewer MUST use that result instead of marking
  the claim "not replayed". Until it exists, FR-009 holds.
- **FR-028**: The assertion check MUST point at
  `clean-code/references/tests.md` for what makes a test valuable, rather
  than restate it, so #987's change to that reference reaches the reviewer
  with no edit here.

### Key Entities

- **Obligation**: A behavior the test plan says a change must show, with an
  id such as `O3`, a source, an expected outcome, and a disposition the
  planning agent set.
- **Status**: The reviewer's finding for one obligation at the reviewed head:
  verified, exempted, accepted risk, or unresolved. A status can differ from
  the plan's disposition, since a `planned` obligation can still be unresolved
  when its test asserts too little.
- **Testing report**: One reviewer's report for one run, written to the run's
  reports folder, holding the identity lines, the obligation table, the four
  dimension sections, the findings, and the verdict.
- **Testing group**: A review group a repository adds, whose skill is
  `testing-review`.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In the seeded walkthrough, with every test passing, the testing
  group reports all 3 seeded defects: the missing critical case, the weak
  assertion, and the unjustified exclusion.
- **SC-002**: In the same walkthrough, the plan's identity and `git status`
  are unchanged after the testing run.
- **SC-003**: Every example report in the skill counts under `wfctl review
  check`, and the same report with an earlier commit in its `Reviewed` line
  doesn't.
- **SC-004**: Every report in the walkthrough has one row per obligation in
  the plan, and no exempted or accepted-risk row reads verified.
- **SC-005**: In the walkthrough's disposition table, 0 testing findings are
  rejected without evidence, and each unresolved obligation is either fixed
  by a commit or escalated.
- **SC-006**: The full test suite, the linters, and the type check pass, and
  the existing tests for the `security` and `code` groups pass unchanged.

## Validation Strategy _(mandatory)_

1. `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`,
   through one full `wfctl verify` before the PR.
2. New unit tests: the example reports count, the report contract names the
   four statuses and the identity lines, the panel skill's pointer names an
   existing heading, the documented group snippet parses, and the text of
   `opening-a-change`, `test-planning`, its two references, and `AGENTS.md`
   carries the rules FR-013, FR-016, FR-020, and FR-021 add.
3. Reused tests: the stale-report test in `tests/test_review.py`, the group
   order test in `tests/test_review_config.py`, and
   `tests/test_skill_cross_references.py`.
4. `uv run wfctl install-skills`, then the walkthroughs C10 to C15 in
   `quickstart.md`, run in a scratch repository: the seeded change for User
   Stories 1 to 3, a missing plan and pending evidence, a stale input and a
   ruled-out exemption, two reviewers who disagree, and an accepted risk
   naming an agent. The cases `/test-planning` adds for FR-022 to FR-028 run
   in the same repository: an open pre-code finding, a stale `Assessment`,
   an unchanged reader of changed code, and a sign-off stop at the round cap
   under auto-approve.
5. `uv run wfctl doctor` after installing, and the release note
   `changes/879.addition.md`.
6. `uv run wfctl check config`, since the docs' snippet is checked against the
   same parser.

## Assumptions

- Pre-specify design context loaded from
  `specs/879-post-code-testing-review/design.md`.
- #878 merges the `testing-review` skill before this branch implements. This
  branch adds no file to that skill until then.
- The pilot in #881 decides whether wfctl's own `wfctl.json` gains the testing
  group and how many reviewers it has, so this branch leaves that file alone.
- #873 decides whether a plan edit after the testing run should leave the
  group behind. Until then, commit freshness stays the only freshness rule.
- #880 defines the mutation and exploration evidence format. Until it does,
  FR-012's first half has nothing to read, and FR-024's rule has no survivor
  to judge.
- #912, #961, #986, #987, #1046, and #1059 each own a check or a rule this
  review reads. This branch builds none of them. It reads what they produce
  once they exist (FR-023, FR-025 to FR-028), and until then the reviewer
  does the matching check itself or notes the gap, as each requirement says.
- PR #1030 adds guidance that stops an agent sign-off while a testing
  question is open. FR-025 extends that stop to the post-code review, and
  the wording follows #1030's once it merges.
