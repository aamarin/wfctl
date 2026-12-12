# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | cecbff1c0264d6a7d30009e89e1a82f6ba505352 | technical strategy |
| spec.md | 53975baff3bbf6b45284984e2991662c105065fc | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 30fc795e93875b871cb7c4ed8e2179cea5114f41 | design-record index |
| docs/architecture/design/1107-restart-checks-end-refusal-first.md | 997597596082b6131066caf6311ba5bfac042645 | design record |
| docs/architecture/a-client-attaches-to-a-runtime-it-never-owns.md | 4bd8efaf6796023d86609379dfc74735db86ae1b | accepted record the plan cites |
| research.md | 8776f5df1e9139b9d7efa66d929f5a3f26a37f85 | planning evidence |
| data-model.md | e8f7a31a790b3b87961ddd1e54865b6e5a74be84 | planning evidence |
| quickstart.md | 533ec73af0045169f314432213ce606b335d70e1 | planning evidence |
| contracts/restart-notices.md | 68292328543f45700b10f60a3a8cce953aec2adf | planning evidence |
| test-plan.md | b9e34be578241555738791c9a7715d10c6c9f5e5 | test plan |
| testing-review.md | 16bb21e5cb2f829be84f0adc8b928f6800fea535 | testing review |
| plan-review.plan.md | f49d97c8b1ae6e640d4cb2ee91e5ab3bae8716e7 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and reliability applied in its reliability
  half only, for the reason the earlier report gave. The change gates nothing
  a caller could bypass, but it runs unattended and can hold a pane (PR-013)
- Changed since the earlier report: `plan.md § Project Structure` gains the
  `docs/reference.md` row and a paragraph on how `end_cmd` gets the relation
  and on `_restart.py`'s module docstring. Reviewed together with
  `research.md R1`, which still describes `end_cmd`'s refactor, and the
  `test-plan.md` cases that exercise `end_cmd` (C4, C13, C14)
- Inputs re-read in full because they changed: `plan.md`, `test-plan.md`,
  `testing-review.md`, and the design record
  `1107-restart-checks-end-refusal-first.md`, whose `§ Assumed` now names the
  stale-identity bet. Every other row matches its earlier identity
- Existing code inspected: `wfctl/cli.py` `end_cmd` (the early
  `session_started` exit, then `report.session_holder == "other"`),
  `wfctl/evidence/_events.py` `session_open_for`, `wfctl/session/_restart.py`
  (module docstring, `find_repo_root`, `run_hook`'s `state_dir.is_dir()`
  return), `wfctl/session/_session.py` (imports: stdlib, `wfctl.core`,
  `wfctl.evidence` only), `wfctl/session/__init__.py` (lazy table),
  `.github/scripts/check_imports.baseline` (no `session` line),
  `docs/reference.md` line 1229 (the `Stop` hook row)
- Issue #1107 read as data
- Reviewers: the lenses above, run in sequence by one agent in a fresh
  context. The testing review's open findings are carried in as PR-014 to
  PR-017

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 5

No BLOCKER findings identified in this review. Eleven earlier findings are
fixed: PR-001 to PR-009, because the testing review marks TR-001 to TR-009
fixed, and PR-010 and PR-011, because `plan.md § Project Structure` now lists
the reference row and the docstring and says where `end_cmd` gets the
relation. The one MAJOR finding is carried from TR-010: a branch with no state
folder returns before the new notice, and no source says what it should show.
PR-012 is still open because `design.md` hasn't changed. PR-013 is narrower:
the record now names the stale-identity bet, but cites a walkthrough that
can't tell it apart.

## Findings

### PR-001: Carried TR-001, the reused C13 asserts neither message nor the `none` refusal

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O16`: now `planned`, with C13 and C14
  - `test-plan.md § Cases C14`: `wfctl end` with no `start` prints
    `_NO_SESSION`, and with another holder prints `_HELD_ELSEWHERE`, each
    with exit 1
  - `testing-review.md` TR-001: fixed
- Finding: TR-001. No case asserted either message.
- Why it matters: `end_cmd` is the refactor site, where the two messages
  could be swapped.
- Suggested response: fixed by C14.
- Corroborated by: testing review (TR-001)

### PR-002: Carried TR-002, C4 compares the predicate with itself

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases C4`: a real event log per relation, asserting the
    `data-model.md` values for `wfctl end` and `decide`
  - `testing-review.md` TR-002: fixed
- Finding: TR-002. C4 had no expected values.
- Why it matters: a predicate that refused `unknown` would have passed.
- Suggested response: fixed by C4's expected values. The narrower gap left
  is PR-017.
- Corroborated by: testing review (TR-002)

### PR-003: Carried TR-003, `run_hook`'s identity wiring is shown for one input only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases C5`: six parametrized rows, including no `start`,
    own `end`, a matching identity, no identity, and the
    `CLAUDE_CODE_SESSION_ID` fallback
  - `testing-review.md` TR-003: fixed
- Finding: TR-003. C5 ran one environment.
- Why it matters: a hook that always read `unknown` would have passed.
- Suggested response: fixed by the C5 rows. The row still missing is PR-014.
- Corroborated by: testing review (TR-003)

### PR-004: Carried TR-004, one notice per session isn't shown through `run_hook`'s event write

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O19` and `§ Cases C5`: two `run_hook` calls
    on one state folder, the second printing nothing and appending no second
    `hold-session`
  - `testing-review.md` TR-004: fixed
- Finding: TR-004. Nothing showed the event write that silences the next
  reply end.
- Why it matters: a hook that printed without appending would repeat the
  notice.
- Suggested response: fixed by O19 and C5.
- Corroborated by: testing review (TR-004)

### PR-005: Carried TR-005, C7 has no expected delivery until C8 runs

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases C7`: three calls, each starting `send <handle>` and
    carrying its text, nothing else run
  - `testing-review.md` TR-005: fixed
- Finding: TR-005. C7 asserted whatever the sender did.
- Why it matters: a sender that dropped the handle or a text would have
  passed.
- Suggested response: fixed by the delivery-independent assertions. Whether
  C7 fails before its code is PR-015.
- Corroborated by: testing review (TR-005)

### PR-006: Carried TR-006, O10 omits US2 scenario 2

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O10`: `/end-session restart`, then after the
    recorded stop `/clear` then `/start-session`, 5 out of 5 cycles
  - `testing-review.md` TR-006: fixed
- Finding: TR-006. The `/clear` and `/start-session` sequence had no
  obligation.
- Why it matters: a `/start-session` misfire is the harm #1107 names.
- Suggested response: fixed by O10.
- Corroborated by: testing review (TR-006)

### PR-007: Carried TR-007, O13's no-takeover rule is shown only by absent texts

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases C5`: records every subprocess call and appended
    event, asserts no `start` or `end` event, and names O13
  - `testing-review.md` TR-007: fixed
- Finding: TR-007. "No texts" didn't show "no `wfctl start`".
- Why it matters: FR-008 is the boundary the record rules on.
- Suggested response: fixed by C5. The wrong exception in O13 is PR-016.
- Corroborated by: testing review (TR-007)

### PR-008: Carried TR-008, P11 cites a walkthrough that doesn't read the skill text

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Failure families P11` cites C16, and `§ Obligations O18`
    carries `install-skills` and a pane exercise if the skill is edited
  - `testing-review.md` TR-008: fixed
- Finding: TR-008. Nothing read the skill against the new notices.
- Why it matters: the skill's account of the holds could go stale silently.
- Suggested response: fixed by O18 and C16.
- Corroborated by: testing review (TR-008)

### PR-009: Carried TR-009, edited existing tests and SC-003 aren't listed

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`, the list of four edited existing tests, which
    names both files this review found the old `hold` string in
  - `test-plan.md § Obligations O17` traces SC-003
  - `testing-review.md` TR-009: fixed
- Finding: TR-009. Edits to existing tests weren't listed and SC-003 traced
  to nothing.
- Why it matters: an edit to an existing test read the same as a weakened
  assertion.
- Suggested response: fixed by the edited-tests list and O17.
- Corroborated by: testing review (TR-009), this review (the second file)

### PR-010: The plan lists no change to the reference docs or the module docstring that describe the hook

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Project Structure`: `docs/reference.md` "the Stop hook row
    lists the new hold-session notice"
  - `plan.md § Project Structure`, the paragraph after the tree:
    `_restart.py`'s module docstring "gains `wfctl.session._session`"
  - `wfctl/session/_session.py` imports only stdlib, `wfctl.core`, and
    `wfctl.evidence`, so the widened import keeps the fast path off the CLI
- Finding: two descriptions the change makes untrue were not in the file
  list.
- Why it matters: the reference row is what a user reads to learn why a pane
  held.
- Suggested response: fixed by the revised `§ Project Structure`.
- Corroborated by: single reviewer

### PR-011: The plan doesn't say where `end_cmd` gets the relation it hands `end_refuses`

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Project Structure`: `end_cmd` keeps its early
    `session_started` check, then refuses through
    `end_refuses(report.session_holder)`, choosing `_HELD_ELSEWHERE` for
    `other`
  - `wfctl/cli.py` `end_cmd`: the early exit precedes `resolve_spec_dir` and
    `build_report`, and `session_open_for` returns `none` only when
    `session_started` is false, so after the early exit the report's relation
    is never `none`
- Finding: the plan left two readings open.
- Why it matters: one of them moved the pipeline inference ahead of the
  `none` refusal.
- Suggested response: fixed by the plan's paragraph. `research.md R1` still
  says only "in place of its two inline checks", which the plan now narrows
  without contradicting.
- Corroborated by: single reviewer

### PR-012: `design.md` says #1107 closes without User Story 2, and the spec says it doesn't

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md § Open Questions`: "#1107 closes with states 2 and 3 only"
    (identity unchanged since the earlier review)
  - `spec.md § Clarifications`, second answer: the PR "references #1107
    instead of closing it"
  - `plan.md § Order of work` and `test-plan.md § Escalations E2` follow the
    spec
- Finding: the two inputs still disagree on whether the issue closes when no
  delivery passes C8.
- Why it matters: whoever writes the PR body from `design.md` would close the
  issue with a question still open.
- Suggested response: none in `plan.md`. `design.md`'s line is stale.
- Corroborated by: single reviewer

### PR-013: A hook identity that is present but different holds every restart, and the walkthrough the record cites can't see it

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - design record `§ Assumed`, second bullet: now says a present but
    different identity reads `"other"` and holds where `wfctl end` would
    pass, that the fail-safe claim covers only a missing one, and that "The
    C9 walkthrough in a real pane is what checks this"
  - `test-plan.md § Cases C9`: a conversation that didn't run `wfctl start`,
    crossing the threshold, where a `hold-session` notice is the expected
    outcome whether the hook's identity is current or stale
  - `test-plan.md § Cases C8` and `§ Obligations O10`: five full restart
    cycles in one pane, where a stale identity after the first `/clear`
    would show as `hold-session` in cycle 2. `plan.md § Order of work` lands
    User Story 1 before C8, so C8 runs with the new hold in place, but
    neither document says C8 is where the bet is checked
  - `research.md R1`: unchanged, and still doesn't cite the auto-continue
    hook, which reads the holder from the same `Stop` environment today
- Finding: the record now states the right failure direction, which was the
  first half of the earlier finding. The check it names can't tell a stale
  identity from a correct hold. C8 can, but only by its five-cycle outcome,
  and an implementer who saw cycle 2 hold would read it as a delivery
  failure.
- Why it matters: the wrong bet turns the restart off for unattended runs
  after their first restart, the failure this change exists to remove.
- Suggested response: name C8 rather than C9 in the record's bet, and say in
  C8 that a `hold-session` notice in any cycle after the first disproves the
  bet rather than the delivery.
- Corroborated by: single reviewer

### PR-014: Carried TR-010, a branch with no state folder returns before the new notice

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C5`: the "no `start`" row runs over "one state
    folder" the case creates
  - `wfctl/session/_restart.py` `run_hook`: returns None before `decide` when
    `state_dir.is_dir()` is false, with the comment "A branch wfctl never ran
    on has no log to remember a decision in"
  - `spec.md` US1 scenario 2 ("nobody has run `wfctl start` on the branch")
    and `SC-001` expect one notice
  - `plan.md`, `research.md R1`, and `data-model.md` don't say what a branch
    with no state folder shows
- Finding: TR-010. The likeliest never-started branch has no folder, so the
  hook stays silent, and C5 passes on a folder it made. The plan would have
  to choose between silence and a notice it can't record, and no source
  makes that choice.
- Why it matters: FR-002's notice is unshown for the very case scenario 2
  names, and an implementer has to guess which behavior is intended.
- Suggested response: as TR-010 says, add a C5 row with no state folder and
  its expected outcome, or take the choice to the maintainer. Whichever is
  chosen belongs in `research.md R1` or `data-model.md`, so the plan states
  it too.
- Corroborated by: testing review (TR-010); this review confirmed the early
  return in `run_hook`

### PR-015: Carried TR-011, C7 is marked failing before, but passes on today's sender

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C7`: `Fails before` is `yes`
  - `wfctl/session/_restart_send.py` `_send` already runs `workmux send
    <handle>` with the text and nothing else
- Finding: TR-011. The case's assertions describe today's behavior.
- Why it matters: the failing-test-first rule can't be met by a case that
  passes today.
- Suggested response: leave `Fails before` blank until the C8 delivery's
  arguments are added.
- Corroborated by: testing review (TR-011)

### PR-016: Carried TR-012, O13's subprocess exception omits the hook's `git rev-parse`

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O13`: "runs no subprocess except the
    `workmux list` handle lookup"
  - `wfctl/session/_restart.py` `find_repo_root` runs `git rev-parse
    --show-toplevel` on every reply end over the threshold, and `run_hook`
    passes the handle lookup to `decide` only for the `end` path
- Finding: TR-012. The exception as written is wrong on both paths.
- Why it matters: the assertion fails on the existing git call, or gets
  loosened until it shows nothing.
- Suggested response: allow the `git rev-parse` call, and the handle lookup
  on the `end` path only, and assert no `wfctl` or pane call.
- Corroborated by: testing review (TR-012); this review confirmed both calls

### PR-017: Carried TR-013, C4's `unknown` row omits a recorded holder with no identity

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C4`: the `unknown` row is "`start` with no identity
    presented"
  - `wfctl/evidence/_events.py` `session_open_for` returns `"unknown"` also
    when the recorded holder has no identity, which is every branch started
    before identities were recorded
- Finding: TR-013. One of `unknown`'s two causes has no row.
- Why it matters: a hook that treated an identity-less holder as `other`
  would hold every older branch and still pass C4.
- Suggested response: add a C4 row whose `start` carries no identity, with an
  identified caller, expecting exit 0 and `end`.
- Corroborated by: testing review (TR-013)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | research.md R1; design record § Decision | covered; PR-013 |
| FR-002 | data-model.md § Restart decision; contracts § Notices | covered, except a branch with no state folder; PR-014 |
| FR-003 | data-model.md § State transitions | covered |
| FR-004 | research.md R1; plan.md § Project Structure (`end_refuses`, `end_cmd` paragraph) | covered; PR-017 |
| FR-005 | data-model.md § Holder relation (`unknown` passes) | covered; PR-017 |
| FR-006 | research.md R3, R4; contracts § What the worker sends | open until C8, as the spec allows; PR-015 |
| FR-007 | contracts § Notices (`hold`) | covered |
| FR-008 | plan.md § Constitution Check; design.md § Boundaries | covered; PR-016 |
| FR-009 | design.md § Behavior | covered; PR-016 |
| FR-010 | research.md R2; data-model.md § State transitions | covered |
| SC-001 | data-model.md; contracts | covered; PR-014 |
| SC-002 | research.md R3; quickstart.md C8 | covered; PR-013 |
| SC-003 | contracts § Notices; test-plan.md O17 | covered |
| SC-004 | research.md R1 | covered |

## Assumptions challenged

- The `Stop` hook's environment carries the conversation's current identity.
  The record now states both failure directions. The check it cites doesn't
  observe the stale one (PR-013).
- A never-started branch has a state folder. Not stated anywhere, and
  `run_hook` returns before any decision when it doesn't (PR-014).
- `end_cmd` and the hook compute the same relation. Checked again:
  `build_report` calls `session_open_for` with `_caller_identity()`, and
  after `end_cmd`'s early exit the relation can only be `self`, `other`, or
  `unknown`, so `end_refuses` sees the same set the hook does less `none`,
  which the early exit already refuses.
- Importing `wfctl.session._session` from `_restart.py` keeps the reply-end
  path off the CLI. Checked: `_session.py` imports only stdlib,
  `wfctl.core`, and `wfctl.evidence`. The record's `§ Considered` still
  describes `_restart.py`'s imports as stdlib, `core`, and `evidence`, which
  the plan widens by one in-package module without changing the reason.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The hook reads the holder through `session_open_for` and one shared
  predicate rather than copying `end_cmd`'s rule, so a new holder state edits
  one place.
- `plan.md` keeps `end_cmd`'s early `session_started` exit, so a branch with
  no `start` still refuses without running the pipeline inference.
- `research.md R2` puts the holder check before `find_children` for a stated
  reason: the subagent notice names a command `wfctl end` would refuse.
- `plan.md § Order of work` lands User Stories 1 and 3 before the
  walkthrough-dependent story, so the unverified part can't hold up the rest.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
