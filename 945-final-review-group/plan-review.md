# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 06f5e170d8a3178668eec71ddc99f720a5911809 | technical strategy |
| spec.md | f32b004c044e3afd517ffc38e448988e2ea22027 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | d3eb3a4b00a95bc5dbe7d9f4b0bcbcd03d26780a | design-record index |
| docs/architecture/design/945-first-group-rule-in-unreviewed.md | 86456fea88c5752beb8b15adfb59237cc6782817 | design record |
| docs/architecture/first-review-group-sign-off.md | 77ec3062857ce67904699dda6928d58b37f6a029 | level-2 record the plan names (proposed) |
| docs/architecture/first-review-group-runs-once.md | a175e51d7d07bd90dc9f2c7a134e842b5dce40dc | level-2 record superseded by the one above |
| research.md | 9a242237cd23ec5f1dc92414daa7103cc2dfc923 | planning evidence |
| data-model.md | cbf7c7d1416afc42ba3775ade806d32dbe21754f | planning evidence |
| quickstart.md | e7d0ea975d9ac512ad6706667d7483c4d11db950 | planning evidence |
| contracts/review-config.md | 936027370b30eef726e8ad04ac979b8456bdb01c | planning evidence |
| scans/clarify.md | 30d850054bc2d32fc2861d92a4a3760c5361d244 | clarify scan |
| exceptions/consumer-repo/brainstorm.software-design.md | 6b66fa615c65d40c9556044e42d852bb83d6e155 | pass exception |
| plan-review.plan.md | 6d3bfca0c9eb29eb221c24da90335e0cc923b5b3 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity matches the earlier report's `plan.md`
  row, so this review starts from that report and the diff of the copy against
  `plan.md`
- Changed in `plan.md`: `§Summary` (the third `check config` finding, the
  `--group` sign-off can't skip security or code, the refusal and skills name
  the sign-off), `§Technical Context` Scale/Scope, `§Source Code`
  (`_review_config.py` docstring, `start()` asks `unreviewed`, the `--head`
  check and note repair in `cli.py`, `AGENTS.md`, `docs/reference.md`, new
  `test_review_cli.py` cases), and `§Order of work` steps 1, 6, 7, and 8.
  Reviewed together with every trace row that points into those sections.
- Inputs that no longer match the earlier report, each re-read in full with the
  whole of `plan.md` reviewed against it: `spec.md` (US2 refusal text and
  scenario 6, US3 examples, US4 scenario 4, FR-002, FR-006, FR-006a, SC-002),
  `design.md`, `research.md` (R-004, R-008, R-009), `data-model.md`,
  `quickstart.md` (steps 3, 9, 13, 14), `contracts/review-config.md`, and both
  records. `first-review-group-runs-once.md`, `scans/clarify.md`, and the
  exception match.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the change
  loosens the check the worktree guard and the `review` job use to refuse a PR
  with unreviewed commits, adds a new form of a person-only command, and adds a
  note line CI trusts
- Design records: 1 listed in design.md
  (`docs/architecture/design/945-first-group-rule-in-unreviewed.md`, proposed).
  The level-2 records `first-review-group-sign-off.md` (proposed) and
  `first-review-group-runs-once.md` (accepted, superseded by the first) were
  read because the plan and design.md name them.
- Existing code inspected: `wfctl/_review.py` (`start`, `coverage_from_state`,
  `unreviewed`, `pending_at_head`), `wfctl/cli.py` (`_record_review_note`,
  `review_sign_off_cmd`), `wfctl/_review_config.py` module docstring,
  `docs/reference.md` lines 300–350 and 404, `AGENTS.md` § Declaring
  reviewers, `opening-a-change/SKILL.md` lines 85–100
- Reviewers: the four lenses above, run in sequence by one agent with a fresh
  context

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. All six findings the earlier
review left open are fixed: PR-004, PR-006, PR-012, PR-013, PR-014, and PR-015.
One new MINOR finding: three places say every sign-off gives each group more
rounds, which the `--group` sign-off doesn't, and the plan doesn't name them.

## Findings

### PR-001: `review sign-off` re-adds the first group through its note check

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Summary` third paragraph and `§Order of work` step 6
  - `research.md §R-007`
- Finding: Fixed in an earlier re-review and still holds.
- Why it matters: The sign-off screen lists the same groups as the guard.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: `opening-a-change` still runs every group every round, in the old order

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Source Code` and `§Order of work` step 8, `quickstart.md` step 8
- Finding: Fixed in an earlier re-review and still holds.
- Why it matters: The shipped skill follows the new order.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: Whether the "one first group" check applies to the branch's copy is unstated

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R-008`, `data-model.md §Group`, `plan.md §Order of work`
    step 1 and the US3 note, `quickstart.md` steps 9 and 10
- Finding: Fixed in an earlier re-review and still holds. R-008 now covers the
  security-and-code check too.
- Why it matters: The US3 tests and the quickstart have one expected outcome
  per branch.
- Suggested response: None.
- Corroborated by: adversarial implementation, verification

### PR-004: Places that state the old run order and the sign-off aren't in the plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Source Code`: `docs/reference.md` ":306 run order and `when`;
    :404 sign-off row names --group", and "module docstring names the new
    order" on `_review_config.py`
  - `plan.md §Order of work` step 8: names both
  - `docs/reference.md` line 306 and `wfctl/_review_config.py` line 8: the
    sentences the plan names, as described
- Finding: Both files and the sign-off row are now in the plan.
- Why it matters: The reference page will match the new order.
- Suggested response: None. A related sentence on the same page is PR-016.
- Corroborated by: requirements and traceability

### PR-005: "An ancestor of the head" is wider than "a commit on the branch"

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-004`, `research.md §R-001`, `plan.md §Order of work` step 4
- Finding: Fixed in the earlier re-review and still holds. R-004 now carries the
  same condition (PR-012).
- Why it matters: The guard and the `review` job agree when the reviewed
  commit has reached the trunk.
- Suggested response: None.
- Corroborated by: security and reliability, architecture and boundaries

### PR-006: Whether `security` or `code` may carry `"when": "first"` is unanswered

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-002` and US4 scenario 4: `when` on `security` or `code` is a
    `check config` finding, with the reason
  - `data-model.md §Group` Validation 3 and `contracts/review-config.md`: the
    message, and that it applies in every copy
  - `first-review-group-sign-off.md` "Must keep catching" item 9 and
    §Consequences
  - `plan.md §Summary`, `§Order of work` step 1 ("three `check config`
    findings"), `quickstart.md` step 14
  - `quickstart.md` step 9 and the US3 examples now mark `docs` and
    `money-rules` first, not `security`
- Finding: Answered: neither built-in group can be first, so `--group` can never
  skip security or code. The record, spec, data model, contract, quickstart,
  and plan agree, and SC-002 now counts 9 forms to match the record.
- Why it matters: The path the record decided against is closed by a check.
- Suggested response: None.
- Corroborated by: security and reliability, architecture and boundaries

### PR-007: The accepted level-2 record doesn't mention the sign-off release

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/first-review-group-sign-off.md` §Decision,
    §Consequences, §Owns truth
- Finding: Fixed in the earlier re-review and still holds.
- Why it matters: The governing record states the sign-off path.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-008: Where the refusal sits inside `start()` is unstated

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Order of work` step 7: refuses before `_tally_round`
  - `wfctl/_review.py` `start` (lines 1154–1186): `_tally_round` runs inside
    the start lock after the range and cap checks, so a refusal ahead of it
    spends no round
- Finding: Fixed in the earlier re-review and still holds.
- Why it matters: A refused start spends no round.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-009: The per-copy check doesn't see two first groups that only a merge brings together

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Summary` fourth paragraph and `research.md §R-008` Limit
- Finding: Fixed in the earlier re-review and still holds.
- Why it matters: A reader of R-008 knows which case is uncovered.
- Suggested response: None.
- Corroborated by: security and reliability, adversarial implementation

### PR-010: Quickstart step 7 can't be run by the agent, and expects a prompt that won't appear

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md` steps 7, 11, 12, and 13 name who runs them
- Finding: Fixed in the earlier re-review and still holds.
- Why it matters: The end-to-end checks can be run.
- Suggested response: None.
- Corroborated by: adversarial implementation, verification

### PR-011: Two knock-ons of R-008 aren't carried through

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R-008` Consequence and `plan.md §Order of work` US3 note
- Finding: Fixed in the earlier re-review and still holds.
- Why it matters: The US3 tests have a trunk that doesn't trip R-008.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-012: `review start`'s release condition drops "a branch commit"

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R-004` Decision: `start` passes state coverage to
    `unreviewed` and refuses while it lists the first group, "a branch commit
    that is the head or an ancestor of it, the same condition R-001 gives"
  - `spec.md §FR-006`: "It lifts exactly when the unreviewed-commit check stops
    listing the first group"
  - `plan.md §Source Code` (`start() refuses other groups while unreviewed()
    lists the first`) and `§Order of work` step 7, with a test that puts the
    first group's recorded commit on the trunk
  - `contracts/review-config.md`: "The refusal lifts exactly when `unreviewed`
    stops listing `rabbit`"
  - `wfctl/_review.py` `start` (line 1118): already takes `branch`, which
    `unreviewed` needs for `commit_range`
- Finding: `start` asks `unreviewed` rather than keeping its own copy of the
  rule, and the test covers the trunk case.
- Why it matters: `review start` and the guard can't disagree about the first
  group.
- Suggested response: None.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-013: Whether `--group` keeps the `--head` requirement is unstated

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-006a`: "It MUST take `--head` and refuse a head other than the
    branch's"
  - `contracts/review-config.md` § `wfctl review sign-off --group <name>`:
    required under Claude Code, refused before anything is written
  - `plan.md §Order of work` step 6: "the same `named_head_refusal` as the
    ordinary form before writing anything"; `§Source Code` test "`--group`
    with a wrong `--head`"
  - `research.md §R-009` Head and repair
  - `wfctl/cli.py` `review_sign_off_cmd` (lines 8326–8332): the ordinary form
    runs `named_head_refusal` before its note repair, which the plan mirrors
- Finding: The `--group` form goes through the same named-head check.
- Why it matters: The user's prompt shows which commit they approve.
- Suggested response: None.
- Corroborated by: security and reliability

### PR-014: What `--group` does when the first group owes nothing is unstated

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-006a`: says so and writes nothing, unless its own state
    sign-off is at the head and the note is missing
  - `contracts/review-config.md`: the "nothing unreviewed" and "recorded ... as
    a review note" outputs
  - `data-model.md §First-group sign-off` Rules, `research.md §R-009`,
    `plan.md §Order of work` step 6, `§Source Code` tests "`--group` with
    nothing owed, and its note repair", `quickstart.md` step 13
  - `wfctl/cli.py` `_record_review_note` (line 7828): returns False when the
    note already holds the line, so "writes the note again" in step 6 and
    data-model and "the note is missing" in FR-006a describe the same behavior
    if the new path reuses it, as the ordinary form does
- Finding: The repair path is stated and tested.
- Why it matters: A failed note write can be repaired without an ordinary
  sign-off.
- Suggested response: None.
- Corroborated by: security and reliability, adversarial implementation

### PR-015: Nothing tells the agent the release exists when the first group can't run

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md` US2 refusal text and `contracts/review-config.md`: a third line,
    "If rabbit can't run, ask the user to sign off on rabbit alone: wfctl
    review sign-off --group rabbit --head <sha>"
  - `spec.md §FR-006`: the refusal names the `--group` sign-off
  - `plan.md §Order of work` step 7 (the refusal names it) and step 8 (both
    skills and `AGENTS.md` say to ask for `--group`, never an ordinary
    sign-off); `quickstart.md` step 3 checks the line
- Finding: Both the refusal and the shipped guidance name the route.
- Why it matters: An unattended session asks for the narrow sign-off.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-016: Three places say every sign-off gives each group more rounds

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-006a` and `research.md §R-009`: the `--group` sign-off "doesn't
    open a new round window"
  - `docs/reference.md` lines 341–343: "Past the cap, `review start` refuses
    until a person runs `wfctl review sign-off` ... Each sign-off resets every
    group's rounds."
  - `AGENTS.md` line 402: "each sign-off gives every group the cap's number of
    rounds again"
  - `wfctl/agents/skills/opening-a-change/SKILL.md` lines 94–95: "A sign-off
    gives each group `review.rounds` more rounds"
  - `plan.md §Source Code`: names `docs/reference.md` lines 306 and 404, and
    `AGENTS.md` and `opening-a-change` for other edits, but none of these
    sentences
- Finding: Once `--group` exists, these sentences are untrue for one form of
  the command. The plan touches all three files and says nothing about them.
- Why it matters: An agent at the round cap reads that a sign-off restores
  rounds, and could ask the user for the narrower `--group` sign-off, which
  leaves the cap where it was.
- Suggested response: Add these three sentences to step 8's edits, saying an
  ordinary sign-off restores the rounds and `--group` doesn't.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Order of work 1; data-model.md §Group | covered |
| FR-002 | plan.md §Summary, §Order of work 1; data-model.md Validation 1–3; research.md §R-008 | covered |
| FR-003 | plan.md §Order of work 2; research.md §R-002 | covered |
| FR-004 | plan.md §Order of work 4, 5; research.md §R-001, §R-009 | covered |
| FR-005 | plan.md §Summary, §Order of work 6; research.md §R-007 | covered |
| FR-006 | plan.md §Order of work 7; research.md §R-004; contracts/review-config.md | covered |
| FR-006a | plan.md §Summary, §Order of work 5, 6; research.md §R-009; contracts/review-config.md | covered; PR-016 |
| FR-007 | research.md §R-002, §R-004 | covered |
| FR-008 | plan.md §Summary (implicit) | covered by today's `start` round counting |
| FR-009 | research.md §R-001 | covered |
| FR-010 | plan.md §Technical Context Constraints | covered |
| FR-011 | plan.md §Order of work 8 | covered; PR-016 |
| FR-012 | plan.md §Order of work 3, 8; research.md §R-003 | covered |
| SC-001 | plan.md §Order of work 8; quickstart.md step 8 | covered |
| SC-002 | plan.md §Constitution Check, Validation (9 forms in the record) | covered |
| SC-003 | plan.md §Constitution Check, Validation (5 forms in the record) | covered |
| SC-004 | plan.md §Source Code tests; §Order of work 5, 6, 7 | covered |

## Assumptions challenged

- Plan step 7: `start()` can ask `unreviewed`. Verified: `start` already takes
  `repo_root`, `agent_dir`, and `branch`, the arguments `unreviewed` and
  `coverage_from_state` need, and its caller holds the full group list. The
  refusal has to sit ahead of the `rounds >= cap` check as well as
  `_tally_round`, or a capped group would get the cap refusal instead of the
  first-group one; step 7's "before `_tally_round`" allows either placement.
  Holds, with that note for the implementer.
- Plan step 6 and FR-006a word the repair differently ("writes the note again"
  against "the note is missing"). Verified against `_record_review_note`,
  which adds the line only when absent and returns False otherwise, so the
  ordinary form's repair path already behaves as FR-006a says. Holds if the
  new path reuses it.
- `docs/reference.md` line 306 and `_review_config.py` line 8 hold the sentence
  PR-004 named. Verified.
- Carried from the earlier reviews: an older wfctl ignores the new note line,
  `--group` passes the guard as a plain spelling, and a separate
  `reviews/first-sign-off.json` leaves the round window alone. None of the code
  these rest on changed. The state directory remains writable by the agent, so
  a hand-written `first-sign-off.json` would release the refusal locally and
  feed the `--group` note repair; the repair still needs the user's yes at the
  prompt, and the same exposure applies to `sign-off.json` today.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The PR-006 fix closes the hole by a check rather than by prose: the record's
  ninth "Must keep catching" form, a `check config` finding in every copy, and
  a quickstart step, with the US3 examples moved off `security` so they still
  test the trunk-only rule.
- R-004 now explains why a second copy of the rule in `start` would drift,
  with the concrete trunk case, and step 7 pins a test to it.
- The `--group` contract gives every outcome its own output: signed off,
  nothing needed, note repaired, wrong group, no first group.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
