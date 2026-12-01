# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 29434f53d015da1d7ddac09619a0343d0e994a3c | technical strategy |
| spec.md | e2d82285f022cd994eb74dc1d1f770e46e66040c | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 2fab412a9ccb7013bbc0dec624d75a8806aaa02a | design-record index |
| docs/architecture/accept-supersedes-predecessor.md | a20464771e06efc9ce4bf806da3740934bc49b38 | level-2 record |
| docs/architecture/records-hold-testing-policy.md | dea5be22e29879e4149f2573467845cf8fe19718 | level-2 record |
| research.md | a9917150c22141e3db746a33bf29dbba36ec79e9 | planning evidence |
| data-model.md | 948c929f67b0e9696edc4ee9d3a2fb798cdb0c28 | planning evidence |
| contracts/accept-output.md | 55f482212778afbe6c6477fc43311d32de9cc804 | output contract |
| quickstart.md | 4b698b47c294c411a364cb682f25953487974a9f | planning evidence |
| scans/clarify.md | 8496529da00b0ec3e194b22d953d48b7395de1e8 | clarify scan |
| wfctl/arch/_records.py | c36a4ee0afe8ad38db3f3e256309fd9b104b809d | code inspected |
| wfctl/arch/__init__.py | 8c50858cc8cd97e960b034e1c7473f0521ddbf48 | code inspected |
| wfctl/cli.py | 91cddfb3e40ecbac1c7d707b8cb8900514f55342 | code inspected |
| wfctl/agents/skills/testing-strategy/SKILL.md | 3c40f1710502e2fb81118579a52eaf1aa00e832d | skill inspected |
| wfctl/agents/skills/architecture-decisions/SKILL.md | e21bab172b9f89433cd60150db3c6af862a335b0 | skill inspected |
| wfctl/agents/skills/code-review/SKILL.md | f11cb15f6ebc131af735f0d4cf8c6a95ede21fc4 | skill inspected |
| tests/test_arch_accept.py | 6db103ab7f7c0c125fef027f21662badaf18a749 | tests inspected |
| tests/test_arch_accept_dry_run.py | cb9644b085b68ec882a61ac587ee107a85744560 | tests inspected |
| tests/test_arch_records.py | 50c26a98592111da9ceec568cf9ae73e02d955c4 | tests inspected |
| tests/test_testing_strategy_skill.py | f69e8645b98c3cd21f0874fae60ead2f209a4040 | tests inspected |
| plan-review.plan.md | 7142ec584a9da9e722156cafc517f083efadc0d5 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification.
- Conditional lenses: security and reliability applied, for the same reasons as
  the earlier review. The accept writes a second, already-accepted record, and
  the two-file write can fail halfway.
- Changed since the earlier report: `plan.md §Approach, arch_accept_cmd` step 2,
  `§Skills`, and `§Project Structure`. Reviewed together with the parts that
  refer to them: `contracts/accept-output.md §Refuse`, `cli.py` lines 3158 to
  3194, and `testing-strategy/SKILL.md` lines 311 and 324.
- Every other input row of the earlier report matches its file now. Those
  inputs were not re-read in full.
- Constitution: `.specify/memory/constitution.md` is absent. The plan takes its
  gates from `AGENTS.md`.
- Existing code inspected: `wfctl/cli.py` lines 3150 to 3200
  (`arch_accept_cmd` block and refusal printing), plus the earlier review's
  reading of `wfctl/arch/_records.py`.
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 6

No BLOCKER findings identified in this review. PR-002 is fixed. PR-003 and
PR-004 are narrowed but each keeps one part open in `plan.md`. The one MAJOR
finding, the interaction with open PR #907, is unchanged.

## Findings

### PR-001: The plan does not say what happens when the agent-run accept from PR #907 accepts a revision

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `spec.md §Assumptions`: "PR #907 changes who may run the accept. This
    change keeps to the part of the accept that writes files, so the two can
    merge in either order."
  - `plan.md §Technical Context, Constraints` and `§Approach, arch_accept_cmd`:
    the predecessor check and the second write go into `arch_accept_cmd`, and
    the change since the earlier review does not touch this.
  - PR #907 moves the body of `arch_accept_cmd` into a shared
    `_accept_record(..., agent)` and adds `wfctl arch agent-accept`, which
    reserves accepts of trunk records and person-accepted records for the user.
  - `docs/architecture/accept-supersedes-predecessor.md §Consequences`: "the
    agent still can't run it unprompted. That's why this change needs no
    threat model."
- Finding: Once both changes merge, the predecessor logic sits either inside
  the shared function, where an agent accepting its branch's revision can mark
  a person-accepted trunk record superseded, or only on the person's path,
  where an agent-accepted revision leaves both records `accepted`. Neither
  artifact picks one, and the record's reason for skipping a threat model stops
  being true. `tasks.md` T032 hands the question to the maintainer, which is a
  route to a decision and not a decision in `plan.md` or `spec.md`.
- Why it matters: The choice decides whether an unattended run can end a
  person-accepted decision.
- Suggested response: State in the spec and plan what `agent-accept` does with
  a revision whose `supersedes` names a person-accepted record, and revise the
  record's threat-model sentence to match, or state that this change merges
  first and that #907 must carry the rule.
- Corroborated by: architecture and boundaries, security and reliability

### PR-002: The code-review skill and a skill test still say `/testing-strategy` marks the old policy

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Skills`: now lists `wfctl/agents/skills/code-review/SKILL.md`
    line 53 and two docstrings in `tests/test_testing_strategy_skill.py`.
  - `plan.md §Project Structure`: adds `code-review/SKILL.md` and
    `test_testing_strategy_skill.py  # docstrings only` to the tree.
- Finding: The earlier plan edited only two skills, which left the code-review
  line and two test docstrings describing a removed mechanism.
- Why it matters: A reader of the skill would have been told to expect a later
  agent run that never comes.
- Suggested response: Fixed by the revised `plan.md §Skills`.
- Corroborated by: requirements and traceability

### PR-003: The plan does not list every testing-strategy line that depends on section 7

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Skills`: now says "Sections 8 - 12 keep their numbers", which
    settles the numbering half of the finding.
  - `plan.md §Skills` still says only "and the lines that send the reader to
    it".
  - `wfctl/agents/skills/testing-strategy/SKILL.md` lines 311 ("run
    /testing-strategy again to mark <old slug> superseded") and 324 ("Marked
    <old slug> superseded by <slug>.") cite no section number.
- Finding: The renumbering question is answered. The plan still does not
  enumerate the two output-template lines, which "the lines that send the
  reader to it" does not cover, since neither cites section 7. `tasks.md` T022
  lists both lines, so the gap is in the plan and not in the task list.
- Why it matters: An implementer working from `plan.md` can leave the skill
  printing an instruction to rerun it for a step it no longer has.
- Suggested response: Name lines 311 and 324, or the section 12 template, in
  the plan's edit list.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-004: The refusal layout beside `kind_refusals` and the location line is left open

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Approach, arch_accept_cmd` step 2: now says the supersedes line
    follows the lines `accept_blockers` returned, under the `✗` header, and
    that `kind_refusals` lines "still print after the header block". This
    matches `wfctl/cli.py` lines 3158 to 3191 and fixes the ordering half of
    the finding.
  - `wfctl/cli.py` line 3193: the trailing location line names
    `record.path`, the revision.
  - `contracts/accept-output.md §Refuse`: shows the supersedes line and
    nothing after it.
- Finding: The plan does not say whether the location line names the older
  record's path for a predecessor refusal, such as a missing `## Log`. As
  written it names the revision, the file the reader does not need to change.
  `tasks.md` decides the revision stays and the refusal line names the older
  record, which is not stated in `plan.md`.
- Why it matters: Tests assert on exact output, and two implementers working
  from `plan.md` could write different tests for the same refusal.
- Suggested response: State in the plan that the location line still names the
  revision, as `tasks.md` does.
- Corroborated by: adversarial implementation and verification

### PR-005: The failed-write path does not say how the reason shows a path, or how a test triggers it

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Approach, arch_accept_cmd` step 4: on `ValueError` or `OSError`,
    print `✗ x could not be marked superseded: <reason>`, unchanged since the
    earlier review.
  - `wfctl/arch/_records.py` lines 1458, 1470, 1475: `_set_status` raises with
    the absolute path in the message.
  - `plan.md §Project Structure`: `test_arch_accept.py` covers "failed write"
    with no method named.
- Finding: The plan still does not say whether `<reason>` goes through path
  shortening, or name the patch point for a test. `tasks.md` T010 and T011
  settle both (`_arch_location`, monkeypatching `wfctl.arch.supersede`).
- Why it matters: The edge case is the one path where the two records end up
  disagreeing, and its test is the only evidence it prints the hand-fix line.
- Suggested response: Add the shortening and the patch point to the plan.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-006: The promotable listing and the module's `accept` do not see the predecessor check

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Approach`: states the listing gap and its reason, unchanged.
  - `wfctl/arch/_records.py`, `accept` docstring: the module owns the invariant
    "and every caller gets it."
- Finding: The plan does not state that `_arch.accept`, called by anything
  other than the CLI, accepts a revision with no predecessor check. `tasks.md`
  T004 puts that sentence in the docstring of `predecessor_outcome`, which is
  not the plan.
- Why it matters: PR #907 adds a second caller of the same path.
- Suggested response: Record both gaps in the plan as accepted constraints and
  name the follow-up that closes them.
- Corroborated by: architecture and boundaries

### PR-007: The level-2 record's refusal and leave cases no longer match the clarified spec

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/accept-supersedes-predecessor.md §Decision`: refuses an
    `accepted` record with no `status` line or no `## Log`, and promises a line
    naming the successor, unchanged (identity matches the earlier review).
  - `spec.md §Clarifications` and `§User Story 3` scenario 4: the accept refuses
    any older record whose status is empty, and a superseded record whose `Log`
    names no successor prints a line that names none.
- Finding: The record and the spec still disagree in two cases. `tasks.md` T028
  schedules the amendment, so this stands until the task runs.
- Why it matters: The maintainer accepts the record's text as the decision.
- Suggested response: Revise the proposed record's Decision to match the
  clarified spec before it is accepted.
- Corroborated by: architecture and boundaries

### PR-008: SC-002's two-line diff fails for a record whose last line has no newline

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-002`: "The older record's diff is exactly 2 lines."
  - `wfctl/arch/_records.py` lines 1419 to 1420: `_append_log` adds a line
    ending to the previous line when it has none.
  - `plan.md`: does not mention the case.
- Finding: With a `## Log` as the last section and no final newline, `supersede`
  changes three lines. `tasks.md` T008 has fixtures end in a newline, and the
  plan and spec say nothing.
- Why it matters: A test of SC-002 with such a fixture fails, and one that
  avoids it leaves the edge untested.
- Suggested response: Note the case as an accepted exception to SC-002, or say
  the fixtures end in a newline.
- Corroborated by: adversarial implementation and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Approach, arch_accept_cmd step 4 | covered |
| FR-002 | plan.md §Summary, reuse of `supersede` | covered, see PR-008 |
| FR-003 | plan.md §Approach, predecessor_outcome table | covered |
| FR-004 | plan.md §Approach, arch_accept_cmd step 2 | covered, ordering now stated; see PR-004 for the location line |
| FR-005 | plan.md §Approach, predecessor_outcome table | covered |
| FR-006 | plan.md §Approach, arch_accept_cmd step 4 | covered |
| FR-007 | plan.md §Approach, arch_accept_cmd steps 2 and 3 | covered; `check-accept` calls the same function |
| FR-008 | plan.md §Approach, step 1 and the re-accept paragraph | covered |
| FR-009 | plan.md §Approach, arch_accept_cmd step 4 | covered, see PR-005 |
| FR-010 | plan.md §Approach, arch_accept_cmd step 5 | covered |
| FR-011 | plan.md §Constitution Check, narrow accept path | covered for this branch; see PR-001 for #907 |
| FR-012 | plan.md §Skills | covered for the three named skills; see PR-003 |
| SC-001 | plan.md §Approach | covered |
| SC-002 | plan.md §Summary | PR-008 |
| SC-003 | plan.md §Approach, refusals before any write | covered |
| SC-004 | plan.md §Approach, step 5 | covered |
| US1 scenarios 1 to 5 | plan.md §Approach and §Project Structure tests | covered |
| US2 scenarios 1 to 4 | plan.md §Approach, predecessor_outcome table | covered |
| US3 scenarios 1 to 4 | plan.md §Approach, predecessor_outcome table | covered |
| US4 scenarios 1 to 3 | plan.md §Approach, step 3 | covered |
| US5 scenarios 1 and 2 | plan.md §Skills | covered, see PR-003 |
| Edge: failed write | plan.md §Approach, step 4 | PR-005 |
| Edge: two revisions name one record | predecessor_outcome table, superseded by another | covered |

## Assumptions challenged

- The supersedes refusal prints after the `accept_blockers` lines and before
  `kind_refusals`. Verified against `cli.py` lines 3158 to 3191: `blockers` print
  in the header block and `refusals` print after it.
- `format_log_line` is now listed in the plan's tree and export line. The
  export in `wfctl/arch/__init__.py` matches `tasks.md` T005.
- The two PRs can merge in either order. Not verified, see PR-001.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `predecessor_outcome` reuses `validate`'s wording and `_log_bounds`, so
  `wfctl arch check`, the check, and the write agree on the same record.
- Computing the outcome before the `blockers` check makes the dry run and
  `check-accept` make every refusal the real run makes.
- The redraw path is excluded by one condition at the top, so FR-008 needs no
  second code path.
- The plan now states the refusal ordering in terms of the two functions that
  produce it, which a test can assert on.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
