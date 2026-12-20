# Testing review: A PR merges only on a review judged by `main`'s current rules

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 631cc3e3ce050a2fdf1d3b8399b05b855e26a1d4 | test plan |
| design.md | 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c | design |
| spec.md | b07854b319c170bede4e6e28a50380ce1f3d08c8 | requirements |
| agreed-scope.md | bf3cd21fdb4c2f0c7d2d637e7088eed22147bcbe | issue |
| docs/architecture/review-judged-by-current-rules.md | 9ad7d90b061aef4407dd71bb96b5b3304629931b | record |
| docs/architecture/design/1318-rules-check-in-wfctl.md | 7e009dc718b1e0a179e42fa67ad75f9863334985 | design record |
| plan.md | dfb148f15aacee3e46836a0e622491f161cbf893 | plan |
| research.md | e191d564052fcdd93e076c780cf63d08e0962e98 | research |
| data-model.md | 09ade69c7ecd017b0a5ec613deecb2f0981c421a | data model |
| quickstart.md | e69d6eccfa033b514e42c9193234ae1e71eeede6 | quickstart |
| contracts/check-reviews.md | 9dc912e54ad7cb741f36594daded1ae9bd3853f0 | contract |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 34fa10ca290065b4cb21b283132d4ae6ec983a20
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O13, C18, FR-012
- Evidence: an earlier test-plan.md O13 didn't require the read-back to confirm
  the up-to-date setting, and C18 didn't read AGENTS.md's ruleset section.
- Why it matters: the docs could ship without the read-back that the accepted
  record relies on for a drifted ruleset (E9).
- Response: O13 requires the read-back commands to report the setting as
  `true`, and C18 reads the ruleset section and runs those commands.

### TR-002 · MAJOR · fixed

- About: O8, C11
- Evidence: an earlier test-plan.md C11 checked only that both values pass
  through `env`.
- Why it matters: a rules commit read from `pr/` would make every run look
  current.
- Response: C11 asserts `rev-parse HEAD` in `trusted`, the exact default
  branch expression, and that both options name the two variables.

### TR-003 · MAJOR · fixed

- About: O16, C23
- Evidence: an earlier test-plan.md C23 didn't say which merge base the rules
  commit holds.
- Why it matters: code that checks one base could pass the case.
- Response: C23 puts the base that plain `git merge-base` prints in the rules
  commit, and asserts which base that is.

### TR-004 · MAJOR · fixed

- About: record E4
- Evidence: no earlier test-plan.md case retargeted a stacked PR.
- Why it matters: only GitHub's refusal stops that head.
- Response: O18 and C27 add the sandbox case.

### TR-005 · MAJOR · fixed

- About: O11, C15
- Evidence: an earlier test-plan.md C15 could see the merge refused for another
  reason.
- Why it matters: the case could pass without showing that a restored pass
  can't merge.
- Response: C15 records that the re-run succeeded on the old `main` commit,
  every required check is green, and the branch being out of date refuses the
  merge.

### TR-006 · MAJOR · fixed

- About: O4, P2
- Evidence: no earlier test-plan.md case passed an empty default branch, or two
  empty values.
- Why it matters: code that tests the options for truth skips the freshness
  check.
- Response: C24 and C25 add both.

### TR-007 · MAJOR · fixed

- About: FR-013
- Evidence: no earlier test-plan.md row traced the release note.
- Why it matters: the plan didn't show the requirement.
- Response: O19 and C26 name the `release-note` check and
  `changes/1318.change.md`.

### TR-008 · MINOR · open

- About: O16, C23
- Evidence: test-plan.md § Cases C23 has only the refusing arrangement, and no
  other case builds a head with two merge bases.
- Why it matters: code that refuses every head with two merge bases passes all
  cases.
- Response: add a two-base head whose rules commit contains both, and expect
  today's verdict.

### TR-009 · MINOR · open

- About: O10, C14
- Evidence: spec.md US3 scenario 3 says `check reviews` lists the merge commit
  "for every group". test-plan.md § Cases C14 is
  `test_range_keeps_a_conflict_resolved_by_keeping_the_branchs_side`, which
  asserts `commit_range` only.
- Why it matters: the case shows the range keeps the merge, not what the command
  lists for each group.
- Response: name a `check reviews` case, or say in O10 that every group shares
  the range.

### TR-010 · MINOR · open

- About: C15, C16
- Evidence: test-plan.md § Cases leaves `Fails before` blank for both cases,
  § Policy says the change alters behavior, and neither § Assumptions nor
  § Completion criteria asks for a run with the up-to-date rule off.
- Why it matters: with no run under the old setting, nothing shows that the
  sandbox can tell the two settings apart.
- Response: record a control run with the rule off, where the merge is allowed,
  then mark the cases `yes`, or say why they can't fail before.

### TR-011 · MAJOR · fixed

- About: O14, C19
- Evidence: an earlier test-plan.md C19 didn't say that the other required
  checks are green.
- Why it matters: a missing or failing check among the other five also refuses
  the merge.
- Response: C19 records that every other required check is green and that
  `review` is the one check blocking the merge.

### TR-012 · MAJOR · fixed

- About: O4, O15, C6, C20, C22, C24, C25
- Evidence: earlier test-plan.md cases asserted only exit 1, which an
  unreviewed commit also gives.
- Why it matters: code that skips the freshness check could pass them.
- Response: all five run on a fully reviewed head and assert the
  `✗ can't check reviews:` line that names the cause.

### TR-013 · MAJOR · fixed

- About: O3, C5, FR-004
- Evidence: an earlier test-plan.md C5 didn't assert the remedy.
- Why it matters: a message with no remedy passed the case.
- Response: C5 asserts that the failure says to update the branch or push a
  commit, since a re-run uses the same rules.

### TR-014 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria names the cases and run URLs, and
  no check. The testing policy says every change passes the five `wfctl verify`
  commands, and spec.md § Validation Strategy asks for one full `wfctl verify`.
- Why it matters: a reader of the criteria could call the change done with only
  its own cases run.
- Response: add a full `wfctl verify` to the criteria.

### TR-015 · MAJOR · fixed

- About: O6, C21, P5, FR-007
- Evidence: an earlier test-plan.md C21 stated no outcome, and no history in
  which the default branch and the head's `wfctl.json` trunk give different
  results.
- Why it matters: code that reads the head's trunk key could pass the case.
- Response: C21 makes the rules commit older than the default branch's newest
  commit in the head but containing the declared trunk's, and expects exit 1
  with the rules-older line naming the default branch. Code that reads the
  trunk key finds the rules current and doesn't print that line.

### TR-016 · MAJOR · open

- About: O13, C18, FR-011, FR-012
- Evidence: test-plan.md § Cases C18 says to follow the steps, "check each
  command and name exists", and read AGENTS.md's ruleset section and run its
  read-back commands, "seeing the up-to-date setting reported". It doesn't
  check that the close-and-reopen procedure is gone, or that the reason not to
  rebase and the conflict review are there, which O13 and FR-011 require. It
  also doesn't say the ruleset section has to name the setting. AGENTS.md
  already has `gh api repos/{owner}/{repo}/rules/branches/main`, which returns
  the rule's parameters.
- Why it matters: the walkthrough can pass with the old procedure still in
  `docs/reference.md`, or with AGENTS.md's ruleset section unchanged.
- Response: C18 lists what to find: no close-and-reopen step, the
  update-by-merge step, the reason not to rebase, the conflict review, the
  worktree sync, and the setting's name in AGENTS.md's ruleset section.

### TR-017 · MINOR · open

- About: O12, C16, C17
- Evidence: test-plan.md § Cases C16 and C17 expect the run to name the rules
  commit. The design record says the trusted checkout already logs `main`'s
  commit with `git log -1 --format=%H`.
- Why it matters: both can be met by the checkout step's log, with no line from
  `check reviews`. C7, C8, and C11 still cover that line and its wiring.
- Response: name the line, `Judged by the review rules at <default> <sha7>.`,
  in the check step's output.

### TR-018 · MINOR · open

- About: O1, O2, C1, C2
- Evidence: test-plan.md § Cases C1 and C2 read the rules in `main.json`. No
  case, and no existing test in `tests/test_ruleset.py`, asserts
  `"enforcement": "active"` or an empty `exclude` list.
- Why it matters: all the ruleset cases pass on a file that enforces nothing on
  `main`. The committed file says `active` today, and this change doesn't edit
  it.
- Response: C2 also asserts `enforcement` is `active`, and that the conditions
  include `refs/heads/main` and exclude nothing.

### TR-019 · MINOR · open

- About: O4
- Evidence: data-model.md says the `main` commits in the head are invalid when
  "there is no common commit", and plan.md raises `ReviewError` for it. No case
  in test-plan.md § Cases builds that head.
- Why it matters: code that loops over an empty list of merge bases would pass
  the head. GitHub opens no PR between unrelated histories, so only a local run
  is likely to reach it.
- Response: add the case, or leave it as a known gap.

## Disagreements

1. spec.md FR-006 says "every result `check reviews` prints" names the rules
   commit, and SC-005 says every run's output does. O5 and the contract limit it
   to a pass and a list of unreviewed commits. I read a "can't check reviews"
   error as no result, so this isn't a finding.
2. plan.md still says the test plan covers "C1 - C23", and its file list leaves
   out C24 and C25. Those lines are in plan.md, not the test plan, so they
   aren't a finding here.
3. C11 changes the check step's command line, so the `CHECK` constant in
   `tests/test_review_workflow.py` has to change with it. The plan doesn't say
   so. The existing test fails until it does, so this isn't a finding.
4. Every case marked `yes` under `Fails before` that passes the new options
   would fail today with "no such option". That satisfies the policy's
   failing-test rule, and the asserted output is what tells the behaviors apart,
   so this isn't a finding.
