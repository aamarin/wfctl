# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | cd7543eb3a3f02883dd46e7adf3e68cd0c1b1d5a | technical strategy |
| spec.md | 434ac84cc9532768b1f82a3099968eb5c0f84ccf | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 2349926aeaf1eac0b5ab494d2b33b367954c4468 | design-record index |
| research.md | 71d29259c4a85a3184685d5d046384cf0dd9419e | planning evidence |
| data-model.md | 171b55f3eb82a547e30677642b703d539bd468df | planning evidence |
| quickstart.md | d7cdd4a8bf92e5928b2076222421621dd635d226 | planning evidence |
| contracts/in-flight-notice.md | b9c6bd23fdf64a90a4bd980daf4ca1f466e133b4 | contract |
| test-plan.md (planned part) | 505fa6d68ec0536fc1724ce89eb42c31f15da90a | test plan |
| testing-review.md | 6bb48a6e8adf666247f3a401131649d409a6d961 | testing review |
| docs/architecture/session-briefing-covers-notices.md | b5958f46053e466e07549ea9438234160d269be2 | accepted record (amended on this branch) |
| docs/architecture/session-report-names-start-route.md | 7119b6f51a5cde88e39847e77debb69699e6e396 | accepted record |
| docs/architecture/question-holds-unattended-run.md | 88acdac991629f5d695677fee62c050f445776fa | accepted record |
| plan-review.plan.md | d719cbda708ab62d89e9bf35f174b73deaf892b2 | base of this re-review |

## Review scope

- Re-review: the copy's identity equals the earlier report's `plan.md` row.
- Changed since the earlier report: `plan.md §Changes 1.1.2`, `§Changes 2.1`,
  and `§Changes 3.2` (diffed against the copy). Reviewed together with
  `spec.md §FR-002`, `§FR-003`, `§FR-004`, `research.md §1`, and the step 7 and 8
  text in `wfctl/agents/skills/start-session/SKILL.md`.
- Inputs whose identity changed: `test-plan.md (planned part)` (93e852ae to
  505fa6d6) and `testing-review.md`, both re-read in full. Every other input row
  matches.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity, dependency
  and feasibility. Security and reliability did not apply, as in the earlier
  report.
- Existing code inspected: step 7 and 8 text in the skill, to check the
  sentences the plan quotes. No test names the two cuts ("Ask only for what you
  need" and "which `git log` shows"). I did not re-measure the drafted wording
  to the byte. By rough count the edits add less than they remove, so the
  4419 figure the plan gives and the limit both look right.
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 3

No BLOCKER findings identified in this review. Nine earlier findings are now
fixed (PR-001 to PR-009). The three open MINOR findings are PR-010 (carried
from TR-005), PR-011 (the order of the briefing and `wfctl ask`), and PR-012
(`research.md` still states the old placement).

## Findings

### PR-001: The plan puts the "asked once" rule where the spec doesn't, and keeps the route items that say to quote

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Changes 2.1.1` to `2.1.3`: step 7 ends on an open question once,
    and each of the two route items gains ", unless it's an open question"
  - `spec.md §FR-002`, `§FR-003`: now matched
- Finding: The revised plan places the rule in step 7 and in both route items,
  as the spec says.
- Why it matters: It was a contradiction between plan and spec.
- Suggested response: Fixed by the revised `plan.md §Changes 2.1`. The one
  stale statement left is PR-012.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: Steps 7 and 8 have no byte headroom, and the plan names one cut of about 40 bytes

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Changes 2.1`: drafted wording, two named cuts with byte counts,
    and a measured 4419 against the limit of 4424
- Finding: The plan now drafts the sentences and pays for them.
- Why it matters: It left the implementer to choose cuts mid-edit.
- Suggested response: Fixed by the revised `plan.md §Changes 2.1`.
- Corroborated by: adversarial implementation, dependency and feasibility

### PR-003: The plan doesn't say whether the closing question is the briefing's text or `wfctl ask`'s

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Changes 2.1.4`: the agent runs `wfctl ask` first, then sends the
    briefing that ends on the question, and no later message repeats it
- Finding: The plan now says which message carries the question and in what
  order. It leaves one conflict, raised as PR-011.
- Why it matters: It decided whether the user saw the question twice.
- Suggested response: Fixed by `plan.md §Changes 2.1.4`.
- Corroborated by: adversarial implementation

### PR-004: The route record says to ask with the quoted action as the default, and the plan calls routes unchanged

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Changes 2.1`, last paragraph: says the record's quoted action is
    one that isn't a question, so the record isn't amended
- Finding: The plan now reconciles the wording and says why no amendment is
  needed.
- Why it matters: A reader of the record could have read the old behavior as
  current.
- Suggested response: Fixed. No disposition was recorded for it in the round
  record.
- Corroborated by: architecture and boundaries

### PR-005: The #1209 edit has no order against the PR and no stated approval

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Changes 3.2`: the edit runs after the PR opens, the PR body
    quotes the old text, the host's permission layer may ask, and an abandoned
    PR restores the old text from the body
- Finding: The order, the approval, and the recovery are now stated.
- Why it matters: It left #1209 describing a rule the skill might not ship.
- Suggested response: Fixed by `plan.md §Changes 3.2`.
- Corroborated by: single reviewer

### PR-006: C3 doesn't show FR-003 in the route items or FR-002 in step 7 (TR-001)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001 is `fixed`. `test-plan.md` C3 now checks step 7,
    each route item by its opening, and the "Before you ask" bullet
- Finding: Carried from TR-001, now fixed.
- Why it matters: It let the route items keep quoting.
- Suggested response: Fixed by the C3 and O2 edit.
- Corroborated by: testing review

### PR-007: O7 and C8 leave out the kept limit and the length bound (TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-002 is `fixed`. O7 now carries the limit and
    SC-001's length
- Finding: Carried from TR-002, now fixed.
- Why it matters: A briefing that dropped a limit passed C8.
- Suggested response: Fixed by the O7 and C8 edit.
- Corroborated by: testing review

### PR-008: O14 lists three cases for a five-place rule (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-003 is `fixed`. O14 now lists seven places with
    cases C1, C2, C4, C5, C6, C11, C12
- Finding: Carried from TR-003, now fixed.
- Why it matters: A reworded rule in an unread place passed SC-004.
- Suggested response: Fixed by the O14 edit.
- Corroborated by: testing review

### PR-009: O12 reads withdrawn while E1 says it stays escalated (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-004 is `fixed`, as a recorded disagreement: the
    testing reviewer reads the pair as the plan contract's shape for an answered
    entry. The round record `findings/plan-review/001.json` gives the same check
    as the rejection
- Finding: Carried from TR-004. The testing review no longer holds it open, so
  this carried finding follows it. The testing review still has the maintainer
  confirm at the PR that the 2026-12-15 decision covers this delivery. That
  confirmation is a PR item, and it doesn't hold the plan.
- Why it matters: The PR must not claim criterion 4 closed, and
  `spec.md §Clarifications` item 2 already says it doesn't.
- Suggested response: Name the confirmation in the PR body.
- Corroborated by: testing review

### PR-010: FR-009's other rules and two edge cases have no obligation (TR-005)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O9 still covers the permission rule only
  - `testing-review.md` TR-005 is open
- Finding: Carried from TR-005. No disposition was recorded.
- Why it matters: A rewrite of step 7 could drop one of those rules with nothing
  named to catch it.
- Suggested response: Per TR-005, add a `reused` obligation naming
  `test_step_eight_keeps_each_rule_beside_its_condition` and
  `test_a_hook_does_not_end_the_wait_for_an_answer`, and a C8 variant with In
  Flight empty and a question as the first action.
- Corroborated by: testing review

### PR-011: Running `wfctl ask` before the briefing sits against step 7's "its own message, before step 8 starts any work"

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Changes 2.1.4`: the agent runs `wfctl ask` first, then sends the
    briefing
  - `wfctl/agents/skills/start-session/SKILL.md` step 7: the briefing is sent
    "before step 8 starts any work"
  - `question-holds-unattended-run.md §Decision`: the first stop that can show
    the question prints it once
- Finding: The plan doesn't say that `wfctl ask` isn't work in step 7's sense,
  and doesn't say whether the one-time print at the stop counts as a second
  appearance beside the briefing's closing question.
- Why it matters: Two reasonable agents order the two differently, and a
  walkthrough judges by reading with nothing to read against. It costs no
  rework, since the plan's order is clear.
- Suggested response: Add one sentence to the plan or the walkthrough saying
  that `wfctl ask` before the briefing is allowed, and that the stop's print is
  the hold and not a second copy.
- Corroborated by: adversarial implementation

### PR-012: `research.md` §1 still states the placement the plan dropped

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md §1`: "one bullet under step 8's 'On every route'", and rejects
    a sentence in each route item
  - `plan.md §Changes 2.1`: now puts a sentence in step 7 and in each of the
    two route items
- Finding: A planning artifact disagrees with the plan.
- Why it matters: A later reader or `analyze` finds two decisions for one rule.
- Suggested response: Update `research.md §1` to the plan's placement and say
  the byte budget now holds through the two cuts.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Changes 2.1.1 | covered |
| FR-002 | plan.md §Changes 2.1.1, 2.1.4 | covered; PR-011 |
| FR-003 | plan.md §Changes 2.1.2, 2.1.3 | covered |
| FR-004 | plan.md §Changes 2.1 | covered, 4419 stated |
| FR-005 | plan.md §Changes 2.2 | covered |
| FR-006 | plan.md §Design records, Source Code | covered |
| FR-007 | plan.md §Changes 2.3 | covered |
| FR-008 | plan.md §Changes 3.2 | covered |
| FR-009 | plan.md §Summary | PR-010 |
| FR-010 | plan.md §Summary | covered |
| SC-001 to SC-004 | quickstart.md, test-plan.md O7, O14 | covered |

## Assumptions challenged

- That the drafted 4419 bytes is exact. Stated in the plan and not re-measured
  here, though the margin to 4424 looks wide by rough count.

## Reviewer disagreement

- PR-009: the testing reviewer reads O12 and E1 as the plan contract's shape,
  and the first report read them as inconsistent. The testing review now holds
  the first reading and leaves the maintainer's confirmation for the PR.

## Strengths worth preserving

- The plan now carries the exact sentences and their byte cost, which makes the
  limit checkable before tasks.
- Each cut names the place that already states the rule.
- The #1209 edit follows the PR and has a way back.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
