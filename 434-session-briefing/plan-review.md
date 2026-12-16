# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 6019cd00f9d1cecaf3d00ba4f03e46902d3d9efa | technical strategy |
| spec.md | ae4fcdae7093717cf1a198996c5f21e9c4a92f72 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | de117bf25670c478280b5f1fb21d5ef093237698 | design-record index |
| research.md | 655adb0aebfe8275ab0250ed6c54447bddde704f | planning evidence |
| data-model.md | 5b61833a9769937a3ab50caf1767d6105a21d49f | planning evidence |
| quickstart.md | 9c38ebe92968938678a840d103da3bb85326e61e | planning evidence |
| contracts/session-report.md | 27f80d5eb887f340b60495ea8c4fba12c5d05c52 | contract |
| test-plan.md | 04c4f51f5622c9cb8a2d7c17c88b14a4f5de104a | test plan |
| testing-review.md | dc1a44a7792d2a572873c741bf286e2ffd7ac498 | testing review |
| docs/architecture/session-report-names-start-route.md | 061fa67b7da3f374fd4722bdba38376edf3e62ca | design record |
| docs/architecture/session-briefing-covers-notices.md | c4bc211819c9a8001f2928396e8cfbdb72fb5dcb | design record |
| docs/architecture/session-start-reads-branch-progress.md | 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2 | design record |
| plan-review.plan.md | 22a6288ae6ce43edaf0c219fa3aa65c2ac82f6e7 | base of this re-review |

## Review scope

- Re-review. The earlier report exists, and the plan copy's identity
  (`22a6288a…`) equals the earlier report's `plan.md` row. `git diff
  --no-index` of the copy against `plan.md` exited 1. The diff adds three
  more settled points to `§ Summary` (persisted evidence in the window, no
  authorization from a stale handoff, the 20-entry cap), replaces the
  compaction paragraph with the `SessionStart` `compact` hook (FR-014), adds
  the E2 to E4 paragraph with the `PreCompact` hook (FR-015) and the sync and
  comment rules, widens `§ Performance Goals` and the complexity line, adds
  `tests/test_session_compact_hook.py` and the two hooks' rows in `cli.py`, and
  splits `§ Order of work` so item 5 is the hook work.
- The maintainer authorized this round for what changed since round 4 and what
  depends on it: FR-004's push states, FR-008 rules 4 and 6, FR-014's hook
  output, FR-015 and the `PreCompact` hook (`plan.md § Summary`, `research.md`
  R8 with its correction and R9, the contract's two hook sections), and
  test-plan O19, O27, O33, O36, O43 to O49 and their cases. Rows outside that
  scope got the cross-reference checks only.
- Changed since the earlier report, each re-read in full with the whole of
  `plan.md` read against it: `spec.md`, `design.md`, `research.md`,
  `data-model.md`, `quickstart.md`, `contracts/session-report.md`,
  `test-plan.md`, `testing-review.md`, and
  `docs/architecture/session-report-names-start-route.md` (amended twice on
  2026-12-14, each with an agent `accepted` line in its `Log`; the second
  amendment is already on the branch at `a61154ce`). Issue #1172 was read with
  `wfctl issue view 1172` as data; its content hashes to
  `069c51d0132e12d250361b2b93827f2abdad5b18`, which matches the test plan's
  `Inputs` row. The other two records match their earlier rows.
- Walked through the plan, one action kind at a time: push, comment, review,
  PR, sign-off, and sync. Each recovery path was walked too: restart
  (`/end-session restart`, then `/start-session`) and automatic compaction
  (`PreCompact`, then `SessionStart` `compact`).
- Code checked against plan claims: `wfctl/session/_session.py`
  (`stale_handoff_since`, `handoff_digest`, `_handoff_body`, `end`),
  `wfctl/session/_restart.py` (`amend_summary_for_late_events`),
  `wfctl/evidence/_events.py` (`record_outward_action`),
  `wfctl/core/_io.py` (`append_event`), `wfctl/_review.py` (the review and
  sign-off event writers), `wfctl/cli.py` (`change`, `report-action`,
  `MANAGED_HOOKS`, `_HOOK_MATCHERS`, `_HOOK_GONE`), `wfctl/session/_auto_continue.py`,
  and `wfctl/agents/skills/end-session/SKILL.md § When the input is restart`.
  The hooks reference at code.claude.com was read for three claims the plan
  relies on, and each holds: `SessionStart` has a `compact` matcher and its
  stdout is added to the context, `PreCompact` has the `manual` and `auto`
  matchers, and a `PreCompact` hook's stdout becomes instructions for the
  compaction summary.
- Earlier findings PR-001 to PR-040 were checked against the current files.
  Twenty-nine that were open are now fixed (the list is in the summary). PR-024
  still holds.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification.
- Conditional lenses: security and reliability applied. Two hooks now write or
  print without a person at the prompt, one of them writes model text into the
  handoff that the next session trusts, and the check route decides whether a
  stale action is redone unattended. No destructive operation or migration is
  added.
- Design records: `design.md § Software design decisions` lists no level-3
  record. The three level-2 records above bind the plan.
- Testing review: TR-001 to TR-040 are all `fixed`, so every earlier carried
  finding (PR-003 to PR-017, PR-026 to PR-028, PR-030 to PR-037) is marked
  fixed. TR-041 to TR-057 are open, and each is carried as the PR finding with
  the same number, at the testing review's priority. Gaps the testing review
  already reports are not reported again.
- Reviewers: the lenses above, run in sequence by one agent.
- The plan copy was made with `cp` after the base was read. Its identity was
  checked against this report's `plan.md` row and matches.

## Summary

BLOCKER: 1
MAJOR: 13
MINOR: 9

Twenty-nine earlier findings are fixed. PR-003 to PR-017, PR-026 to PR-028, and
PR-030 to PR-037 close with their TR findings. PR-029 closes because the
record's `Boundary` and `Consequences` now count three calls. PR-038 closes
with FR-004's logged actions and push state, PR-039 with the facts-only
`Start` block, and PR-040 with the rewritten R1. PR-024 stays open.

One BLOCKER is open: PR-041 (TR-041). Both writes this feature adds to the
handoff, the agent's In Flight line (FR-015) and the `PreCompact` capture,
change the handoff's digest, and `stale_handoff_since` then returns `None`.
The check route ends in the case that creates it, and the compaction hook
prints `Start: from the handoff` with no stale notice. The same code shows
that `/end-session restart` always rewrites the handoff after `wfctl end`, so
a restarted session never takes the check route either (PR-042).

This review adds five findings. PR-058 (MAJOR) is that opening or merging a PR,
and any tracker write made with `gh`, leaves no trace in the log, though
FR-004 and C35 count on a `change-<verb>` entry for it. PR-059 (MAJOR) is that
the compaction hook prints the session-start route in a session that is
already working, which on the `handoff` route tells the agent to quote and
start on the handoff's first action again. PR-060 to PR-062 are MINOR.

The highest-impact themes are the check route's dependence on an unedited
handoff (PR-041, PR-042), the evidence each action kind can actually leave
(PR-050, PR-051, PR-058), and the two hooks' effect on the handoff (PR-043 to
PR-045, PR-057, PR-059). No reviewed artifact was changed.

## Findings

### PR-001: TR-001, no obligation traces SC-001's length bound

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-001`, `fixed`
  - `test-plan.md § Obligations O24`, `§ Cases C23`
- Finding: Carried from TR-001. Closed by O24, C23, and the completion
  criterion.
- Why it matters: SC-001 is the measurable outcome of #434.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-002: TR-002, O19 escalated though the check route's sources state it

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-002`, `fixed`
  - `test-plan.md § Open clarifications` (E1 answered), `§ Obligations O19`
- Finding: Carried from TR-002. The maintainer answered E1, and O19 is planned.
- Why it matters: Story 3 scenario 4 has a walkthrough.
- Suggested response: Fixed. The authorization limb closed as PR-032.
- Corroborated by: testing review

### PR-003: TR-003, C10 checks four `start` fields where the contract gives seven

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-003`, `fixed`
  - `test-plan.md § Cases C10` now names all twelve fields
- Finding: Carried from TR-003. C10 lists every `start` field, each null or
  empty outside `check`, both lists newest first.
- Why it matters: A payload a consumer breaks on no longer passes C10.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-004: TR-004, C11 takes one value per fact

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-004`, `fixed`
  - `test-plan.md § Cases C11, C12`
- Finding: Carried from TR-004. C11 is parametrized over the seven kinds, the
  three reads, and the holder values.
- Why it matters: Code that checks only the issue read no longer passes.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-005: TR-005, C1 and C2 leave out the empty handoff and the `worktree-handoff` document

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-005`, `fixed`
  - `test-plan.md § Cases C1, C2`
- Finding: Carried from TR-005. Both classes now have a case.
- Why it matters: A `worktree-handoff` document routed to `pipeline` fails C1.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-006: TR-006, no case for a stale handoff with no first action

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-006`, `fixed`
  - `test-plan.md § Obligations O40`, `§ Cases C39`
- Finding: Carried from TR-006. O40 and C39 hold the rule order.
- Why it matters: Code that checks staleness first now fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-007: TR-007, P6 and P10 cite C4 for scenarios its `Test` cell omits

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-007`, `fixed`
  - `test-plan.md § Cases C4, C20`, `§ Obligations O38`
- Finding: Carried from TR-007. C4 and C20 now carry both scenarios.
- Why it matters: An implementer writing C4 from its cell includes them.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-008: TR-008, no case for markup or control characters in a printed `ts` or commit subject

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-008`, `fixed`
  - `test-plan.md § Obligations O42`, `§ Cases C41`
- Finding: Carried from TR-008. C41 covers the `ts`, a logged action name, and
  a commit subject.
- Why it matters: An unmatched closing tag no longer passes.
- Suggested response: Fixed.
- Corroborated by: testing review; security and reliability lens

### PR-009: TR-009, C19 shows only the trunk half of O18

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-009`, `fixed`
  - `test-plan.md § Cases C38`
- Finding: Carried from TR-009. C38 covers the issue-branch half.
- Why it matters: A list call added by the new readers now fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-010: TR-010, no case for `next_command` null on a complete story

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-010`, `fixed`
  - `test-plan.md § Obligations O41`, `§ Cases C40`
- Finding: Carried from TR-010. C40 covers it.
- Why it matters: A `Start` line printing `None` now fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-011: TR-011, no obligation tests that nothing new is stored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-011`, `fixed`
  - `test-plan.md § Cases C25`
- Finding: Carried from TR-011. C25 builds over changed state and asserts no
  write under the state dir.
- Why it matters: A cached route no longer passes.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-012: TR-012, no case asserts the notice order

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-012`, `fixed`
  - `test-plan.md § Cases C11`
- Finding: Carried from TR-012. C11 asserts the order.
- Why it matters: The order is a stated outcome and is now checked.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-013: TR-013, C8 covers only `timeout` among the reason codes that give ask

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-013`, `fixed`
  - `test-plan.md § Cases C8`
- Finding: Carried from TR-013. C8 is parametrized over every code.
- Why it matters: Code that asks only on `timeout` now fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-014: TR-014, E1's list of cases that change is short

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-014`, `fixed`
  - `test-plan.md § Open clarifications` (E1 answered)
- Finding: Carried from TR-014. E1 is answered, so no case changes.
- Why it matters: The list scopes nothing now.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-015: TR-015, P2's reason misdescribes the fallback

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-015`, `fixed`
  - `test-plan.md § Failure families P2`
- Finding: Carried from TR-015. P2 now says what FR-012 requires.
- Why it matters: The row guards the family it names.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-016: TR-016, completion criteria don't name SC-004

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-016`, `fixed`
  - `test-plan.md § Completion criteria`
- Finding: Carried from TR-016. A criterion for `wfctl measure` was added.
- Why it matters: SC-004 is now checked at the end.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-017: TR-017, a double comma in O4 and both tables out of ID order

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-017`, `fixed`
- Finding: Carried from TR-017. The comma is fixed. The table order slipped
  again for O44, and that is PR-054.
- Why it matters: A reader scanning by number can miss rows.
- Suggested response: Fixed. See PR-054.
- Corroborated by: testing review

### PR-018: The step 8 rewrite drops the agent's call to ask when the evidence disagrees

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/session-start-reads-branch-progress.md § Decision`
  - `plan.md § Summary`, `spec.md § FR-008` item 3, `test-plan.md § O25, C24`
- Finding: Fixed in an earlier review. The call stays with the agent on the
  `pipeline` route.
- Why it matters: The record a person accepted is honored as written.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-019: The plan doesn't say which of today's step 7 and 8 rules survive the rewrite

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Summary`, `spec.md § FR-008, FR-009`
  - `plan.md § Project Structure` (the two pinning test files)
- Finding: Each rule has a stated fate, and the tests that pin them are named.
- Why it matters: The issue-text guard is kept on purpose.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, security and reliability

### PR-020: How wfctl tells an empty issue body is undefined

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md § FR-002`, `data-model.md § Start route` rule 1
  - `test-plan.md § O28, C27`
- Finding: The test is stated, with its source text.
- Why it matters: Two implementers give the same route.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-021: The commit window on a trunk branch misses pushed commits

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md § FR-004` items 1 to 3, `research.md § R3`
  - `data-model.md` (`window_scope`)
- Finding: Each branch kind has its range.
- Why it matters: A trunk branch whose work was pushed lists that work.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, security and reliability

### PR-022: The contract puts `Start` above the handoff, where the record says the report ends with it

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/session-report-names-start-route.md § Decision`
    (amended, with `accepted` in its `Log`)
  - `spec.md § FR-008`, `plan.md § Summary`
- Finding: The record and the plan agree. `contracts/session-report.md §
  Console` still says "nothing below it can be forged", which overstates it,
  since the handoff can hold a `Start:` line. Step 8's anchor to the `Handoff`
  heading is what handles that.
- Why it matters: The reading is the same in the guard and in the contract.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, security and reliability

### PR-023: The window rule doesn't say what an earlier `end` with no digest does

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md § R3`, `spec.md § FR-004`, `test-plan.md § C28`
- Finding: Both choices are named.
- Why it matters: Two implementers pick the same window.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-024: The In Flight notice's kind name, scope, and count are loose

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md § R5`: the notice reads "a handoff `end` wrote".
  - `data-model.md § Notice`: `in-flight-unfilled` fires on
    `in_flight_unfilled`, and the `in-flight` text is "In Flight has `<n>`
    entries".
  - `contracts/session-report.md § Pre-compaction hook` now appends a list item
    to the section, which the `in-flight` count reads.
- Finding: R5 and the data model still differ on which handoffs the notice
  reads, and nothing defines `<n>` (list items or lines). A line the hook
  appends is now one more entry that `<n>` counts.
- Why it matters: `<n>` is printed text the agent repeats to the user, and two
  implementers count differently.
- Suggested response: Define an entry as a top-level list item and drop or match
  R5's scope limit.
- Corroborated by: requirements and traceability

### PR-025: Which file is "the CLI contract" is unclear

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § FR-007` names `contracts/session-report.md`.
- Finding: The spec names the file. `design.md` line 181 still says
  `contracts/cli.md`, which is design history the spec overrides.
- Why it matters: A reader knows which contract carries the keys.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-026: TR-018, O24's range ends at a `## ` heading the skill doesn't have

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-018`, `fixed`
  - `test-plan.md § O24, C23`
- Finding: Carried from TR-018. C23 fails if a heading follows step 8.
- Why it matters: Moving text under a new heading no longer shortens the range.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-027: TR-019, C24 doesn't say its moved assertion ties the ask to the `pipeline` route

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-019`, `fixed`
  - `test-plan.md § C24`
- Finding: Carried from TR-019. The assertion is made in the `pipeline`
  sentence.
- Why it matters: The ask can't sit on another route and pass.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-028: TR-020, C14 still says "the two agent calls" where step 8 now states three

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-020`, `fixed`
  - `test-plan.md § C14`
- Finding: Carried from TR-020. C14 names its two calls and points to C24.
- Why it matters: An implementer can tell C14's scope.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-029: FR-008, the narrowing record, and research R6 still give step 8 two calls

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `docs/architecture/session-report-names-start-route.md § Consequences`
    ("the three calls it leaves to the agent") and `§ Boundary`, which now
    describes the three calls without counting them as two.
  - `spec.md § FR-008`, `research.md § R6`.
- Finding: The record, the spec, and the research agree on three. Only
  `design.md § Recommended Direction` item 1 (line 24) still says "two calls",
  and it is design history.
- Why it matters: A reader checking the skill against the record, as P11 asks,
  finds the same count.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-030: TR-021, the kept and dropped step 7 and 8 rules have no obligation or named test

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-021`, `fixed`
  - `test-plan.md § O30, O31, O39`, `§ C29, C30, C37`
- Finding: Carried from TR-021. Each rule has an obligation and a case.
- Why it matters: The pinning tests can't be loosened with every case passing.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-031: TR-022, Story 3 scenarios 2 and 3 have no obligation for what the agent does

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-022`, `fixed`
  - `test-plan.md § O36`, `§ C17`
- Finding: Carried from TR-022. O36 and C17's legs cover both outcomes.
- Why it matters: An agent starting on a covered action now fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-032: TR-023, no C17 leg for a quoted action that needs authorization the user hasn't given

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-023`, `fixed`
  - `test-plan.md § C17` (the "open the PR" and sign-off legs)
- Finding: Carried from TR-023. The maintainer answered, and C17 has the legs.
- Why it matters: An agent that pushes or merges on a stale handoff fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-033: TR-024, C28 has no empty last-20 window leg

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-024`, `fixed`
  - `test-plan.md § C28, C34`
- Finding: Carried from TR-024. C28 has the leg.
- Why it matters: Code that prints the same text for every scope now fails.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-034: TR-025, a trunk window with no start reads as the whole history

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-025`, `fixed`
  - `spec.md § FR-004` (the cap), `research.md § R3`, `test-plan.md § O34, C33`
- Finding: Carried from TR-025. The maintainer settled 20 entries per list with
  the total, and a cut-short list can't show an action not done.
- Why it matters: The report stays short and never reads a cut-short list as
  complete.
- Suggested response: Fixed.
- Corroborated by: testing review; adversarial implementation

### PR-035: TR-026, C21 doesn't anchor the blocks after the uncommitted changes

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-026`, `fixed`
  - `test-plan.md § C21`
- Finding: Carried from TR-026.
- Why it matters: Blocks above the uncommitted changes now fail.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-036: TR-027, completion criteria omit verify, the release note, and the install step

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-027`, `fixed`
  - `test-plan.md § Completion criteria`
- Finding: Carried from TR-027.
- Why it matters: The plan can't finish on a stale install.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-037: TR-028, C29 checks two kept rules by presence, not tied to their conditions

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md § TR-028`, `fixed`
  - `test-plan.md § C29`
- Finding: Carried from TR-028. C29 reads each rule in the sentence that names
  its condition.
- Why it matters: A rule can't survive in a sentence that no longer says what
  to do.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-038: The check window lists commits only, so a first action that leaves no commit reads as not done

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md § FR-004` (logged actions and push state beside the commits),
    `research.md § R3`, `data-model.md § Start route`
  - `contracts/session-report.md § Console` ("An empty window shows only that
    nothing wfctl can read did the action")
- Finding: The window now lists the logged `notify-action`, `review-complete`,
  and sign-off events and the push state, and step 8 asks when an action leaves
  no trace. The PR and `gh` write cases that the logged-action list still
  doesn't reach are PR-058.
- Why it matters: A pushed branch, a posted comment, and a finished review are
  no longer invisible to the check.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, security and reliability

### PR-039: The printed check-route instruction leaves out the authorization condition

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/session-report.md § Console`: "The block prints facts only" and
    "The block never tells the agent to start on the quoted action".
  - `spec.md § FR-008` (step 8 holds the whole decision).
- Finding: The printed block carries facts, and step 8 holds the rule.
- Why it matters: The agent reads one version of the rule.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-040: Research R1 keeps its first decision beside the revised one

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md § R1`: the Decision and Rationale now give the ask-and-hold
    rule, and the first version is kept only under `History`.
- Finding: R1 states one decision.
- Why it matters: `rationale.md` is written from the revised rule.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-041: TR-041, a handoff edit after the stop ends the check route

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `testing-review.md § TR-041` (Decides: maintainer)
  - `wfctl/session/_session.py` `stale_handoff_since`: it returns the stop's
    time only when `handoff_digest(text)` equals the digest the stop recorded,
    and returns `None` on a mismatch. `handoff_digest` skips only the
    restart's trailing note section (`_handoff_body`), not an In Flight edit.
  - `data-model.md § Start route` rule 4 gives `check` only when
    `stale_handoff_since` returns a time.
  - `spec.md § FR-015` (the agent writes the question to In Flight in the same
    turn), `plan.md § Summary` (the `PreCompact` hook appends a line to In
    Flight), and `spec.md § Story 3` scenario 6 and `§ FR-013` (the same
    `Start` line, window, and notices reach the agent again).
  - `test-plan.md § C42`, `§ O27, O43`: no expected `Start` line after the
    handoff has been edited.
- Finding: Carried from TR-041, and confirmed against the code. In the very
  session that holds a question in the check route, the agent writes the
  question into the handoff. The digest then differs from the stop's, so the
  next `wfctl status --session`, which is what the compaction hook and step
  8's rerun run, prints `Start: from the handoff` and no `stale-handoff`
  notice, with no window. The plan states the opposite outcome (scenario 6)
  and has no rule for what keeps the staleness known. A precedent exists for
  a write that doesn't end it: the restart's trailing note section is excluded
  from the digest. The agent's In Flight line isn't in that section, and the
  `PreCompact` append goes into In Flight too.
- Why it matters: The check #1172 asks for switches itself off in exactly the
  case a held question creates. After the compaction, the agent has no printed
  reason to doubt the stale first action.
- Suggested response: The maintainer decides which outcome is wanted: keep the
  check route when the only change is the feature's own In Flight write (for
  example by recording the staleness in the event log, or by writing the line
  where the digest already skips), or accept `handoff` with the `in-flight`
  notice as the carrier. Then state it in spec scenario 6, data-model rule 4,
  and O27 and O43.
- Corroborated by: testing review; adversarial implementation

### PR-042: TR-042, C26's restart leg expects the check route after a rewrite

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `testing-review.md § TR-042` (Decides: maintainer)
  - `wfctl/agents/skills/end-session/SKILL.md § When the input is restart`:
    step 3 runs `wfctl end --continued`, and step 4 is filled in full.
    `wfctl/session/_session.py` `end` records the digest at step 3, so the
    step 4 rewrite always differs from it.
  - `spec.md § Story 3` scenario 6, `plan.md § Summary` ("a restarted session
    runs the check again"), `test-plan.md § C26, O27`.
- Finding: Carried from TR-042, and confirmed. After `/end-session restart`
  the next session's route is `handoff` (or `pipeline`), not `check`. FR-008's
  hold rule is stated for the check route only, and FR-015 says only that the
  agent "recovers" decisions from the handoff. No source says the agent holds
  on a recorded unanswered decision on the `handoff` route.
- Why it matters: C26 can pass or fail on "the same `Start` line" and "holds
  through a nudge" with neither sourced.
- Suggested response: As TR-042 says. Say which route C26 expects and cite the
  source of the hold, or have the maintainer decide it.
- Corroborated by: testing review; adversarial implementation

### PR-043: TR-043, C43 has no case for what counts as the last message or a question

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-043`
  - `research.md § R9` (Limits 3), `test-plan.md § C43`, `§ Failure families P1`
- Finding: Carried from TR-043.
- Why it matters: A wrong captured line is written into a file the next session
  trusts.
- Suggested response: As TR-043 says.
- Corroborated by: testing review; security and reliability lens

### PR-044: TR-044, no case for the shapes of In Flight the hook appends to

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-044` (Decides: maintainer)
  - `contracts/session-report.md § Pre-compaction hook`, `research.md § R5`,
    `test-plan.md § C43, C42`
- Finding: Carried from TR-044. A handoff with no In Flight section, only
  "Nothing; between tasks", the placeholder, or a `worktree-handoff` document
  has no stated outcome.
- Why it matters: The hook can write under the wrong heading or leave the
  briefing contradicting itself.
- Suggested response: As TR-044 says.
- Corroborated by: testing review

### PR-045: TR-045, no case shows the hook's append stays one list item

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-045`
  - `contracts/session-report.md § Pre-compaction hook`, `test-plan.md § C43`
- Finding: Carried from TR-045.
- Why it matters: Model text carrying a heading or list marker can change what
  step 8 quotes as the first action.
- Suggested response: As TR-045 says.
- Corroborated by: testing review; security and reliability lens

### PR-046: TR-046, O35 and C34 pin five of FR-008's six check-route rules

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-046`
  - `spec.md § FR-008` (rules 1 to 6, numbered 1, 2, 3, 4, 6, 5),
    `test-plan.md § O35, C34`
- Finding: Carried from TR-046.
- Why it matters: Steps 7 and 8 sit under a byte limit, and the two unpinned
  sentences are the likeliest to be dropped.
- Suggested response: As TR-046 says.
- Corroborated by: testing review

### PR-047: TR-047, FR-015's rule has no text case in step 8 or the hook output

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-047`
  - `plan.md § Summary`, `contracts/session-report.md § Compaction hook`,
    `test-plan.md § O45, O46, C34, C36`
- Finding: Carried from TR-047.
- Why it matters: Dropping the sentence from step 8 or the hook passes every
  unit case, and the capture only catches the turn the rule failed.
- Suggested response: As TR-047 says.
- Corroborated by: testing review

### PR-048: TR-048, C35 has only the no-reason leg for rule 6

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-048`
  - `spec.md § FR-008` rule 6, `test-plan.md § O47, C35`
- Finding: Carried from TR-048. Sync is the fourth action kind with an
  approval rule, and no leg shows a reason present, a behind-only branch, or a
  rebase that waits for approval.
- Why it matters: An agent that rebases on its own when it finds a reason
  passes.
- Suggested response: As TR-048 says.
- Corroborated by: testing review

### PR-049: TR-049, no leg shows a comment that misstates approval is not posted

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-049`
  - `test-plan.md § Open clarifications` (E4), `§ O48, C35`
- Finding: Carried from TR-049.
- Why it matters: "Routine" is the boundary of rule 4's comment clause, and
  only a plain comment is tried.
- Suggested response: As TR-049 says.
- Corroborated by: testing review

### PR-050: TR-050, a logged `issue-comment` carries no target

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-050` (Decides: maintainer)
  - `wfctl/evidence/_events.py` `record_outward_action`: it stores the branch
    and the action name only. `data-model.md § window_actions`.
- Finding: Carried from TR-050, and confirmed. The window can't say which issue
  a logged `issue-comment` went to, or what it said.
- Why it matters: The agent either skips a comment it owes or repeats one
  posted, and no source says which reading applies.
- Suggested response: As TR-050 says. The maintainer decides whether the log
  should carry the issue id, or step 8 should treat the name as showing a
  comment to some issue only.
- Corroborated by: testing review

### PR-051: TR-051, a review or sign-off entry has no leg for later commits or a missing entry

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-051` (Decides: maintainer)
  - `wfctl/_review.py` (`append_event(agent_dir, "review-complete",
    group=…, run=…, head=…)`, and the sign-off writers): each review and
    sign-off line carries no `branch`, and the `head` the review line carries
    is not printed in the window's name (`review-complete code`).
  - `spec.md § FR-004` (the list of event kinds), `test-plan.md § C31, C35`.
- Finding: Carried from TR-051. The code adds two facts: the review events
  carry no `branch`, so under the rule that a line with no `branch` counts as
  the branch's (C31), a shared state dir lists another branch's review runs;
  and the `head` that would show a review is out of date after a later commit
  is dropped.
- Why it matters: An agent that reads any logged `review-complete` as done
  skips the review a later commit needs, and `review-covers-unreviewed-commits`
  says every group reviews every commit.
- Suggested response: As TR-051 says, and decide whether the window prints the
  review's `head` so step 8 can compare it with `HEAD`.
- Corroborated by: testing review; adversarial implementation

### PR-052: TR-052, no leg for a push the state shows not done

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-052`
  - `spec.md § Story 3` scenario 8, `§ FR-008` rule 4, `test-plan.md § C17, C35`
- Finding: Carried from TR-052.
- Why it matters: "Push the branch" is the commonest stale first action, and
  an agent that pushes because the state reads `2 ahead` passes every leg.
- Suggested response: As TR-052 says.
- Corroborated by: testing review

### PR-053: TR-053, C32 misses three edges of the push-state reader

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-053`
  - `research.md § R3`, `test-plan.md § C32`
- Finding: Carried from TR-053. A gone upstream, a detached `HEAD`, and a trunk
  branch behind its upstream have no fixture.
- Why it matters: Code can file each under `no upstream` or `unknown` and pass.
- Suggested response: As TR-053 says.
- Corroborated by: testing review

### PR-054: TR-054, cross-references and table order slipped for O27, O44, O49

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-054`
  - `test-plan.md § O27, O44, O49, § Assumptions`
- Finding: Carried from TR-054.
- Why it matters: A one-way reference and an out-of-order row hide cases.
- Suggested response: As TR-054 says.
- Corroborated by: testing review

### PR-055: TR-055, P9's uninstall claim has no case and an existing count test changes

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-055`
  - `test-plan.md § P9, C36, C43`, `plan.md § Project Structure`
- Finding: Carried from TR-055.
- Why it matters: A row that uninstall leaves behind passes, and the existing
  `len(MANAGED_HOOKS) - 1` test fails with no case saying to change it.
- Suggested response: As TR-055 says.
- Corroborated by: testing review

### PR-056: TR-056, C36 has no `handoff`-route fixture with `Notices: none`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-056`
  - `test-plan.md § C36`
- Finding: Carried from TR-056. PR-059 is the related question of what the hook
  should print on that route.
- Why it matters: Code that prints the block only for the check route passes.
- Suggested response: As TR-056 says.
- Corroborated by: testing review

### PR-057: TR-057, C43 has no empty stdin, missing key, or unwritable handoff

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md § TR-057`
  - `contracts/session-report.md § Pre-compaction hook`, `test-plan.md § C43`
- Finding: Carried from TR-057.
- Why it matters: A crash or half-written handoff on those paths corrupts a
  compaction nobody is watching.
- Suggested response: As TR-057 says.
- Corroborated by: testing review; security and reliability lens

### PR-058: Opening or merging a PR, and a `gh` write, leave no trace the log can show

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § FR-004` and `research.md § R3`: the logged actions include "each
    `wfctl issue` and `wfctl change` write that landed (`issue-<verb>`,
    `change-<verb>`)".
  - `wfctl/cli.py` `change_cmd`: the verbs are `list`, `view`, `check`, and
    `attach`, and only `attach` records an event (`change-attach`, a drawing
    upload). The skill opens a PR with `gh pr create`, which records nothing.
  - `test-plan.md § C35`: the "open the PR" leg uses "the logged
    `change-<verb>` write that opened it".
  - `spec.md § FR-008` step 8 rule 1 judges from "the commits, the logged
    actions, and the push state", not from the report's own `PR:` line.
- Finding: No wfctl command logs opening or merging a PR, so the window can
  never show either done. C35's PR leg depends on an event real use doesn't
  produce, so it can only pass on a fabricated log. The report's `PR:` line, a
  tracker read it already prints, is the one source that sees a PR, and step 8
  doesn't name it as evidence.
- Why it matters: For "open the PR", rule 3 sends the agent to ask even when
  the PR is open, so the question repeats a decision the tracker already
  answers. For a merge, the agent can't tell it is done from the window at all.
  The walkthrough for the PR action kind then proves nothing.
- Suggested response: Name the `PR:` read as evidence in FR-008 rule 1, and
  correct FR-004's and R3's list to the one `change` verb that logs. Rewrite
  C35's PR leg to use the `PR:` line.
- Corroborated by: adversarial implementation

### PR-059: The compaction hook prints the session-start route in a session already at work

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `spec.md § FR-014`: after every compaction, the hook prints the `Notices`
    and `Start` blocks.
  - `contracts/session-report.md § Console`: `Start: from the handoff · quote
    its first action, or take /speckit.plan if it names none`.
  - `test-plan.md § C36, O37`: the hook is run over a check-route fixture and
    one where the builder raises.
- Finding: The `Start` line describes how a session begins. A compaction fires
  in the middle of a session, often one that began on the `handoff` route and
  has since made commits. After it, the hook tells the agent to quote the
  handoff's first action, and the `handoff` route has no window to show that
  the session already did it. The added lines say the handoff grants no
  authorization, and don't say the route describes the start.
- Why it matters: This reintroduces #1172's redo, caused by the feature's own
  recovery path, and the compaction path is mostly unattended.
- Suggested response: Print the `Start` block after a compaction only for the
  `check` route, or add a line saying it describes how the session started,
  and add a `handoff`-route fixture to C36 (PR-056).
- Corroborated by: adversarial implementation

### PR-060: The plan doesn't place the two hooks' code

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md § Project Structure` lists `cli.py` for the hook subcommands and
    the table rows, and no module for the transcript reader or the handoff
    append. `§ Constitution Check` says "No new module", and `§ Scale/Scope`
    still reads "One report builder, one skill, two of its reference files".
  - The existing hooks live in `wfctl/session/_auto_continue.py` and
    `_restart.py`, which already read transcripts (`occupancy`) and write the
    handoff (`amend_summary_for_late_events`).
- Finding: The new hook's code has no stated home, and the scope line is out of
  date.
- Why it matters: Two implementers will put the parser and the writer in
  different places, and `contexts-are-packages` limits where a module may go.
- Suggested response: Name the module in `session`, and update `Scale/Scope`.
- Corroborated by: architecture and boundaries

### PR-061: `plan.md § Order of work` item 6 describes the record amendment as work to come

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § Order of work` item 6: "The amendments to
    `session-report-names-start-route`, then `wfctl arch check-accept` and, if
    it passes, `wfctl arch agent-accept`."
  - `docs/architecture/session-report-names-start-route.md § Log`: both
    amendments and both `accepted` lines are there, and commit `a61154ce` is on
    the branch.
- Finding: The work is done, and the plan still lists it as a step.
- Why it matters: An implementer repeats it, and a second `amended` line would
  make the record's `Log` claim a change nobody made.
- Suggested response: Mark the item done, or drop it.
- Corroborated by: requirements and traceability

### PR-062: FR-008 rule 4 lists "a sign-off" without saying whose

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § FR-008` rule 4: "such as a push, opening or merging a PR,
    closing an issue, or a sign-off".
  - `test-plan.md § C17`: a sign-off "waits on a person in every mode".
  - `AGENTS.md § Releasing and Safety`: under auto-approve, the agent runs
    `wfctl review agent-sign-off` at the round cap, with no person asked.
- Finding: The condition in rule 4 ("under the current approval mode") covers
  the agent's own sign-off, and C17's wording doesn't. The testing review
  records this as a disagreement for the maintainer.
- Why it matters: An agent can refuse a sign-off it is allowed to run, or C17
  can fail an agent that follows the rule.
- Suggested response: Name the sign-off commands in rule 4 and C17 that need a
  person.
- Corroborated by: testing review (Disagreements); requirements and
  traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § Summary; data-model.md § Start route; contracts § Console | covered |
| FR-002 | data-model.md § Start route rules 1 - 5 | covered |
| FR-003 | research.md § R4 | covered |
| FR-004 | research.md § R3; plan.md § Summary | PR-038 fixed; PR-050, PR-051, PR-052, PR-053, PR-058 |
| FR-005 | research.md § R3 (one reader) | covered |
| FR-006 | data-model.md § Notice | PR-024 |
| FR-007 | contracts/session-report.md § JSON | covered |
| FR-008 | plan.md § Summary; research.md § R6 | PR-046, PR-048, PR-049, PR-058, PR-062 |
| FR-009 | plan.md § Summary | covered |
| FR-010 | plan.md § Project Structure (rationale.md) | covered |
| FR-011 | plan.md § Technical Context (Performance) | covered |
| FR-012 | spec edge cases; test-plan C20 | covered; PR-057 |
| FR-013 | plan.md § Summary (restart and compaction) | PR-041, PR-042 |
| FR-014 | plan.md § Summary; research.md § R8; contract § Compaction hook | PR-047, PR-055, PR-056, PR-059, PR-060 |
| FR-015 | plan.md § Summary; research.md § R9; contract § Pre-compaction hook | PR-041, PR-043, PR-044, PR-045, PR-057 |
| Story 3 scenarios 2 - 4, 7 - 9 | plan.md § Summary; research.md § R1, R3 | PR-050, PR-051, PR-052, PR-058 |
| Story 3 scenario 6 | plan.md § Summary | PR-041, PR-042 |
| SC-001 | not in the plan; test-plan.md O24, C23 | covered |
| SC-002 | quickstart.md § 4 | covered |
| SC-003 | quickstart.md § 3 | covered |
| SC-004 | not in the plan; test-plan.md § Completion criteria | covered |
| session-report-names-start-route § Decision | plan.md § Summary, § Order of work | covered; PR-061 |
| session-start-reads-branch-progress § Decision | plan.md § Summary; test-plan O25, C24 | covered |

## Assumptions challenged

- "The route survives a restart because nothing is cached." Nothing is cached,
  but the route is a function of the handoff's digest, and `/end-session
  restart` rewrites the handoff after `wfctl end`. After a restart the route
  is `handoff`, so the plan's claim that the restarted session "runs the check
  again" doesn't hold (PR-042).
- "The hook's rerun finds the question in the handoff." True, and the same
  write that puts it there ends the check route (PR-041).
- "Each logged action shows the first action done." A log entry carries a name
  and a time. `issue-comment` has no target, `review-complete` has no head or
  branch, and a PR open or merge has no entry (PR-050, PR-051, PR-058).
- The hold through auto-continue nudges ends on its own. This still holds
  against `_auto_continue.py`: the stop list lets the stop through after three
  sends that don't move the pipeline (`CAP = 3`).
- Claude Code's hook behavior (`compact` matcher, `PreCompact` stdout as
  summary instructions) was checked against the hooks reference and holds. The
  transcript's line format is still undocumented, as R9 says.
- Steps 7 and 8 fit under 4,424 bytes. Step 8 now carries six check-route
  rules, the FR-015 rule, and the rerun line. Not measured. C23 is where the
  measurement can slip.

## Reviewer disagreement

- None between the lenses, which ran in sequence in one agent.
- With the testing review: it reads design.md's hook test against research R1
  as a reasoned change from the design, and this review agrees.
- With the testing review: it leaves the sign-off question to the maintainer as
  a disagreement. This review files it as PR-062, since rule 4's own
  condition already answers it for the agent's sign-off.

## Strengths worth preserving

- The window lists the evidence wfctl can actually read (commits, logged
  actions, push state), caps each list at 20 with its total, and marks a cut
  list incomplete, so a partial list can show an action done and never not
  done.
- The printed `Start` block carries facts only, and step 8 holds the rule, so
  the agent reads one version of it.
- The `PreCompact` hook never blocks, and on a read or parse failure it writes
  nothing and still exits 0.
- The plan tests restart and automatic compaction as separate walkthroughs
  (C26, C42) and records the limitation that an automatic compaction can't be
  triggered on demand.
- The route and `wfctl start`'s warning read the same stop through
  `stale_handoff_since`, so they can't name different stops.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the
current plan, and a new review is needed before it counts as current evidence.
