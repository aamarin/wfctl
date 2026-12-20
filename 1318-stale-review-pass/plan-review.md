# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | dfb148f15aacee3e46836a0e622491f161cbf893 | technical strategy |
| spec.md | b07854b319c170bede4e6e28a50380ce1f3d08c8 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c | design-record index |
| docs/architecture/review-judged-by-current-rules.md | 9ad7d90b061aef4407dd71bb96b5b3304629931b | architecture record |
| docs/architecture/design/1318-rules-check-in-wfctl.md | 7e009dc718b1e0a179e42fa67ad75f9863334985 | design record |
| research.md | e191d564052fcdd93e076c780cf63d08e0962e98 | planning evidence |
| data-model.md | 09ade69c7ecd017b0a5ec613deecb2f0981c421a | data model |
| contracts/check-reviews.md | 9dc912e54ad7cb741f36594daded1ae9bd3853f0 | contract |
| quickstart.md | e69d6eccfa033b514e42c9193234ae1e71eeede6 | planning evidence |
| test-plan.md (planned part) | 631cc3e3ce050a2fdf1d3b8399b05b855e26a1d4 | test plan |
| testing-review.md | f1e33ae2bb9163ddaab9635abe8c9d874c72eb51 | testing review |
| plan-review.plan.md | e05cdab1db814240a1880c51c82e80ff34f6fed5 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since the feature is a
  merge gate. It found nothing beyond the accepted record's threat model
  (E9 to E11, D1)
- Changed since the earlier report: the round 003 entry in
  `plan.md §Reassessment`, the test plan's planned part, and
  `testing-review.md`. The entry was reviewed against every case and obligation
  in the test plan. Every other input matches its row in the earlier report
- Existing code inspected: `check_reviews_cmd` in `wfctl/cli.py`,
  `NoRemoteTrunk`, `trunk_refs`, and `_is_ancestor` in `wfctl/_review.py`,
  `.github/workflows/review.yml`, `.github/rulesets/main.json`,
  `tests/test_review_workflow.py`, `tests/test_ruleset.py`, the C12 test, and
  the read-back commands in AGENTS.md
- Not checked: the state of #1309 and the text it adds to `docs/reference.md`
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 9

No BLOCKER findings identified in this review. PR-001 to PR-007, PR-012 to
PR-014, and PR-017 are fixed. The one open MAJOR finding is the docs
walkthrough, C18, which can pass on docs that weren't updated.

## Findings

### PR-001: Nothing requires or tests the read-back of the up-to-date setting

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §FR-012`
  - `plan.md §The ruleset and docs`: says the read-back commands confirm the
    live ruleset reports the setting as `true`
  - `test-plan.md §Obligations` O13 and `§Cases` C18: both cover the read-back
- Finding: (TR-001) Half of FR-012 was traced to no plan step, obligation, or
  case.
- Why it matters: The docs could ship without the read-back the accepted record
  relies on (E9).
- Suggested response: Fixed by the revised plan and test plan.
- Corroborated by: testing review, requirements and traceability

### PR-002: C11 doesn't check where the two values come from

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C11: asserts the source of both values
- Finding: (TR-002) The case checked the route, not the source.
- Why it matters: A rules commit read from `pr/` would make every run look
  current.
- Suggested response: Fixed by the revised C11.
- Corroborated by: testing review

### PR-003: C23 can pass against code that checks one merge base

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C23: says which base the rules commit holds
- Finding: (TR-003) The case didn't say which base the rules commit holds.
- Why it matters: Code that checks one base could pass the case.
- Suggested response: Fixed by the revised C23.
- Corroborated by: testing review

### PR-004: No case shows the retargeted stacked PR

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O18 and `§Cases` C27
- Finding: (TR-004) A must-keep-catching case of the threat model had no case.
- Why it matters: Only GitHub's refusal stops that head.
- Suggested response: Fixed by O18 and C27.
- Corroborated by: testing review

### PR-005: C15 can pass for the wrong refusal

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C15: records the re-run, the green checks, and the
    reason the merge is refused
- Finding: (TR-005) The case didn't require that out of date was the only thing
  blocking.
- Why it matters: A failed re-run or a missing check also refuses the merge.
- Suggested response: Fixed by the revised C15.
- Corroborated by: testing review

### PR-006: No case for an empty default branch or two empty values

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C24 and C25
- Finding: (TR-006) No case sent an empty default branch or two empty values.
- Why it matters: Code that tests the options for truth skips the freshness
  check.
- Suggested response: Fixed by C24 and C25.
- Corroborated by: testing review, adversarial implementation

### PR-007: The release note traces to nothing

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O19 and `§Cases` C26
- Finding: (TR-007) The test plan didn't show FR-013.
- Why it matters: The requirement had no evidence.
- Suggested response: Fixed by O19 and C26.
- Corroborated by: testing review

### PR-008: No two-base head that should pass

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C23: the refusing arrangement only, and no other case
    builds a head with two merge bases
- Finding: (TR-008) Nothing shows a head with two merge bases passing.
- Why it matters: Code that refuses every such head passes all cases.
- Suggested response: Add a two-base head whose rules commit contains both, and
  expect today's verdict.
- Corroborated by: testing review

### PR-009: C14 shows the range, not what each group is told

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §User Story 3` scenario 3: listed "for every group"
  - `test-plan.md §Cases` C14: asserts `commit_range` only
- Finding: (TR-009) No case reads the command's output for the merge commit.
- Why it matters: The per-group listing is assumed from the shared range.
- Suggested response: Name a `check reviews` case, or say in O10 that every
  group shares the range.
- Corroborated by: testing review

### PR-010: The sandbox cases have no control run

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C15 and C16: `Fails before` blank
  - `test-plan.md §Policy`: the change alters behavior
- Finding: (TR-010) Nothing runs the sandbox with the up-to-date rule off.
- Why it matters: Nothing shows the sandbox can tell the two settings apart.
- Suggested response: Record a control run where the merge is allowed, then mark
  the cases `yes`, or say why they can't fail before.
- Corroborated by: testing review

### PR-011: The design and the contract give different failure messages

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §What the maintainer sees` state 4: "come from main 769d2af,
    which is older"
  - `contracts/check-reviews.md`, the "Rules older" row: "which doesn't include
    it"
  - `plan.md §The command` step 2: "the message in the contract"
- Finding: The design presents its string as the one shown, and the plan follows
  the contract's different one.
- Why it matters: An implementer reading both has two strings. The contract's is
  the accurate one, since with two merge bases the rules commit needn't be older
  than the commit named.
- Suggested response: Make the design's state 4 match the contract.
- Corroborated by: single reviewer

### PR-012: C19 can see the merge refused for another reason

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C19: records that every other required check is green
    and that `review` is the one check blocking the merge
- Finding: (TR-011) The case didn't require the other checks to be green.
- Why it matters: A missing or failing check among the other five also refuses
  the merge.
- Suggested response: Fixed by the revised C19.
- Corroborated by: testing review
- Repeats: PR-005 (a case passes for the wrong reason)

### PR-013: The error cases assert only exit 1

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C6, C20, C22, C24, C25: each runs on a fully reviewed
    head and asserts the `✗ can't check reviews:` line that names the cause
- Finding: (TR-012) On a head with an unreviewed commit, code that skips the
  freshness check passed all five cases.
- Why it matters: The fail-closed behavior of FR-005 and FR-008 would be
  unproven.
- Suggested response: Fixed by the revised cases.
- Corroborated by: testing review, adversarial implementation
- Repeats: PR-005 (a case passes for the wrong reason)

### PR-014: C5 doesn't assert the remedy

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C5: asserts that the failure says to update the branch
    or push a commit, since a re-run uses the same rules
- Finding: (TR-013) A message with no remedy passed C5.
- Why it matters: The maintainer's first try would be a re-run that can't help.
- Suggested response: Fixed by the revised C5.
- Corroborated by: testing review
- Repeats: PR-005 (a case passes for the wrong reason)

### PR-015: The completion criteria name no checks

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Completion criteria`: cases and run URLs only
  - `spec.md §Validation Strategy`: asks for one full `wfctl verify`
- Finding: (TR-014) The criteria don't include the checks every change passes.
- Why it matters: A reader of the criteria could call the change done with only
  its own cases run.
- Suggested response: Add a full `wfctl verify` to the criteria.
- Corroborated by: testing review

### PR-016: The plan's list of cases is out of date

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Constitution Check`: "`test-plan.md`, C1 - C23"
  - `plan.md §Source Code`: `tests/test_review_cli.py  # C5 - C9, C13, C20 - C23`
  - `test-plan.md §Cases`: runs to C27, and C24 and C25 are `check reviews`
    cases
- Finding: The plan leaves out the four cases added after it was written.
- Why it matters: An implementer working from the plan's list would miss the two
  empty-value cases, though the test plan still lists them.
- Suggested response: Update both ranges.
- Corroborated by: single reviewer

### PR-017: C21 states no outcome that tells the two branches apart

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C21: the rules commit is older than the default
    branch's newest commit in the head and contains the declared trunk's, and
    the case expects exit 1 with the rules-older line naming the default branch
  - `spec.md §FR-007`
- Finding: (TR-015) The earlier case stated no outcome, and no history in which
  the default branch and the head's trunk key give different results.
- Why it matters: Code that reads the trunk key could pass the case.
- Suggested response: Fixed by the revised C21.
- Corroborated by: testing review, adversarial implementation
- Repeats: PR-014 (a case passes for the wrong reason)

### PR-018: C18 can pass on docs that weren't updated

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C18: follows the new steps, checks that each command
    and name exists, and runs the ruleset section's read-back commands
  - `test-plan.md §Obligations` O13 and `spec.md §FR-011`: the close-and-reopen
    procedure is replaced, and the docs give the reason not to rebase and how a
    conflict resolution is reviewed
  - `spec.md §FR-012`: AGENTS.md's ruleset section names the setting
  - `AGENTS.md`, ruleset section: already runs
    `gh api repos/{owner}/{repo}/rules/branches/main`, which returns the
    rule's parameters
  - `plan.md §Reassessment`, round 003: says a sweep of every case left each one
    with a result only the intended behavior produces
- Finding: (TR-016) C18 doesn't say what the docs have to contain. It can pass
  with the old procedure still in `docs/reference.md`, or with AGENTS.md's
  ruleset section unchanged.
- Why it matters: FR-011 and FR-012 could go unmet with every case passing. The
  round 003 sweep missed this case.
- Suggested response: Have C18 list what to find: no close-and-reopen step, the
  update-by-merge step, the reason not to rebase, the conflict review, the
  worktree sync, and the setting's name in AGENTS.md's ruleset section.
- Corroborated by: testing review, adversarial implementation
- Repeats: PR-017 (a case passes for the wrong reason)

### PR-019: C16 and C17 can read the rules commit from the checkout log

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C16 and C17: the run names the rules commit
  - `docs/architecture/design/1318-rules-check-in-wfctl.md §Verified`: the
    trusted checkout already logs that commit
- Finding: (TR-017) Both cases can be met with no line from `check reviews`.
- Why it matters: The sandbox and rollout runs might not show the new line.
  C7, C8, and C11 still cover it and its wiring.
- Suggested response: Name the `Judged by the review rules at …` line in the
  check step's output.
- Corroborated by: testing review

### PR-020: No ruleset case asserts enforcement is active on `main`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C1 and C2: read the rules only
  - `.github/rulesets/main.json`: says `active` and excludes nothing today
- Finding: (TR-018) Every ruleset case passes on a file that enforces nothing
  on `main`.
- Why it matters: A later edit could turn the gate off with the tests green.
  This change doesn't edit those keys.
- Suggested response: Have C2 assert `enforcement`, the included ref, and the
  empty exclude list.
- Corroborated by: testing review

### PR-021: No case for a head with no common commit

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `data-model.md` and `plan.md §The freshness function` step 3: no common
    commit is an error
  - `test-plan.md §Cases`: none builds that head
- Finding: (TR-019) The no-common-commit path has no case.
- Why it matters: Only a local run is likely to reach it, since GitHub opens no
  PR between unrelated histories.
- Suggested response: Add the case, or record it as a known gap.
- Corroborated by: testing review

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md §The ruleset and docs | covered |
| FR-003 | plan.md §The freshness function, §The command | covered |
| FR-004 | plan.md §The freshness function, §The command | covered, PR-008 on its tests |
| FR-005, FR-008 | plan.md §The freshness function, §The command | covered |
| FR-006 | plan.md §The command step 3 | covered |
| FR-007 | plan.md §The freshness function | covered |
| FR-009 | plan.md §The workflow | covered |
| FR-010 | plan.md §Summary, today's behavior | covered, PR-009 |
| FR-011 | plan.md §The ruleset and docs, §Order and dependencies | covered, PR-018 on its test |
| FR-012 | plan.md §The ruleset and docs, §Project Structure | covered, PR-018 on its test |
| FR-013 | plan.md §Project Structure | covered |
| SC-001 to SC-005 | plan.md §Design, design.md rollout | covered, PR-010 on the sandbox cases |

## Assumptions challenged

- `origin/<default branch>` is present in the `pr/` checkout. The plan fails
  closed without it.
- GitHub reads `main` for a run after the event that starts it. The accepted
  record marks this undocumented, and the freshness check covers it.
- `plan.md §Reassessment` round 003 says a sweep of every case fixed each one
  that could pass for an unrelated reason. It holds for C9, C17's blocking
  checks, C21, C23, and C27. It doesn't hold for C18 (PR-018).

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §The command` step 1 tests each option against `None`, so two empty
  strings reach the function and fail there, even when the workflow's
  `echo "sha=$(…)"` step hides a failed `rev-parse`.
- The function compares against the default branch it is given and never reads
  `--base` or `wfctl.json`.
- C21 and C23 each build a history in which the wrong code and the right code
  give different results, and say which.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
