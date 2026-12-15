# Testing review: Session briefing and the stale handoff check

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 5c39f511f9617b313918219db3abce7adaa96492 | test plan |
| design.md | de117bf25670c478280b5f1fb21d5ef093237698 | design |
| spec.md | 6d971a30f1cc24daf3c557480b9dddfda53a25ec | requirements |
| plan.md | c49a135891983b6083f33f111978b4454c3e6cac | plan |
| research.md | 90f0e93546a84ea2ce2e51f65743333fe11baa89 | research |
| data-model.md | 5b61833a9769937a3ab50caf1767d6105a21d49f | data model |
| quickstart.md | f65abfd89bb20a20893a7fa9e0add2df19d5bae9 | walkthroughs |
| contracts/session-report.md | af80e1c420c25a8352c7cc2bd77a8bf89de09d64 | contract |
| tests/test_stale_handoff.py | a356d0d1e5fcbabd75004c916cf6f5cfb8267983 | tests C44 names |
| issue #434 | 3fbb22a175b1ee10c2b014aafb471491d955c61a | issue |
| issue #1172 | 069c51d0132e12d250361b2b93827f2abdad5b18 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/session-start-reads-branch-progress.md | 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2 | record |
| docs/architecture/session-report-names-start-route.md | 7119b6f51a5cde88e39847e77debb69699e6e396 | record |
| docs/architecture/session-briefing-covers-notices.md | c4bc211819c9a8001f2928396e8cfbdb72fb5dcb | record |

Every identity matches the plan's `Inputs` table, thirteen of thirteen rows.
The test file is listed because C44 names it.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 9a17d98a38a40e48004e1ae9a32aa9dc1f739d5e
- Context: fresh
- Rubric: a targeted testing-only re-review the maintainer authorized. TR-041 to
  TR-057 were rechecked, and O27, O29, O33, O35, O36, O43, O45, O47, O48, O50,
  and O51 with C17, C26, C29, C32, C34, C35, C42, and C44 were reviewed in
  depth. Other rows got the cross-reference checks only.

Since the last review the two compaction hooks moved to #682 (FR-014, O37, O46,
O49, C36, and C43 withdrawn), the maintainer ruled In Flight out of the stale
handoff digest (O50, C44), the maintainer approved answers for the restart
route, comments on other issues, and reviews made stale by later commits, and
legs were added for TR-046 to TR-053 and for a PR opened with `gh`.

O50's code and tests are already committed (`dedb276a` to `a9ebfa90`). The
pre-code mode judges the plan, so the findings rest on the plan, its sources,
and the tests C44 names. The reviewer also saw the diff of
`wfctl/session/_session.py`, which the caller pointed to. No test was run.

The cross-references were checked row by row. O1 to O51 and C1 to C44 all
exist, every obligation and case name each other, and every case a family row or
a criterion names exists. The first cut heading is the plan's own
`## Assessment`. C17, C18, C26, C35, and C42 meet the policy's walkthrough rule
for a change under `wfctl/agents/`. The tests C19 and C24 name still exist.

The maintainer's five expected outcomes are answered in the table below, since
the plan has to carry cases that would fail if each didn't hold.

| Expected outcome | Obligations and cases | Would fail if it didn't hold? | Open findings |
| --- | --- | --- | --- |
| 1. Recovery doesn't repeat completed actions | O4, O32 to O34, O36, O48, O50, O51, C4, C31 to C33, C35, C44 | Mostly. The window over a stop recorded by an older wfctl and the owed comment on another issue have no case | TR-058, TR-061 |
| 2. The agent preserves the user's decision authority | O19, O35, O36, O47, O48, C17, C34, C35 | Mostly. No case can fail on a rebase made without approval | TR-062 |
| 3. Recovery stays efficient without overlooking outstanding work | O34, C33, C35's more-than-20 legs | Yes | None |
| 4. Outstanding decisions survive restarts and compaction | O27, O43, O45, O50, C26, C42, C44 | Mostly. Compaction recovery is observed, not guaranteed, which the maintainer accepted with the hooks' move. C44 has gaps | TR-059, TR-060, TR-063, TR-065 |
| 5. The plan adequately verifies these behaviors | all of the above | No BLOCKER. Five MAJORs and five MINORs are open | TR-058 to TR-067 |

## Findings

### TR-001 · BLOCKER · fixed

- About: Requirement and risk coverage, SC-001
- Evidence: spec.md SC-001 says "Steps 7 and 8 of the shipped
  `start-session/SKILL.md` are shorter than today's 4,424 bytes". test-plan.md
  § Obligations O24 cites SC-001, § Cases C23 asserts the byte length, and §
  Completion criteria records the `wc -c` figure under `Implementation`.
- Why it matters: steps 7 and 8 could drop the table, add the route text, and
  come out longer with every other case passing.
- Response: fixed by O24, C23, and the completion criterion. The narrower gap
  about where the range ends was TR-018.

### TR-002 · MAJOR · fixed

- About: O19, C17, E1
- Evidence: test-plan.md § Open clarifications holds `E1 answered:
  maintainer: the check route ...`. § Obligations O19 is `planned`, sourced to
  the answer and Story 3 scenario 4, and C17 has the unclear-evidence and nudge
  legs.
- Why it matters: the ask branch is what keeps the agent from starting stale
  work.
- Response: fixed by the maintainer's answer, O19's `planned` disposition, and
  C17's two legs.

### TR-003 · MAJOR · fixed

- About: O9, C10
- Evidence: test-plan.md § Cases C10 now names all twelve `start` fields
  data-model.md § Start route lists (`route`, `reason`, `next_command`,
  `stale_since`, `window_since`, `window_scope` with its three values,
  `window_commits`, `window_commit_total`, `window_actions`,
  `window_action_total`, `window_complete`, `push_state`), null or empty
  outside `check`, both lists newest first.
- Why it matters: a payload missing a field, or listing a window oldest first,
  would have passed the earlier C10.
- Response: fixed by C10's rewrite.

### TR-004 · MAJOR · fixed

- About: O10, C11, scenario selection
- Evidence: C11 is now "parametrized over each of the seven kinds, the issue,
  parent, and PR reads, and the holder values `other`, `none`, and `unknown`".
  C12 adds tracker reads of `ok`, `none`, and `not-applicable` giving
  `Notices: none`, which is the ordinary side of the boundary.
- Why it matters: one value per fact let code pass that checked only the issue
  read, or gave a notice for `none`.
- Response: fixed by C11 and C12.

### TR-005 · MAJOR · fixed

- About: O1, O2, C1, C2
- Evidence: C1 now holds "a `worktree-handoff` document" beside the filled
  handoff, and C2 holds "an empty or whitespace handoff" beside no handoff and
  the placeholder TODO. O1 and O2 state both.
- Why it matters: code that routed a `worktree-handoff` document to `pipeline`
  passed.
- Response: fixed by C1 and C2.

### TR-006 · MAJOR · fixed

- About: O40, C39, data-model rule order
- Evidence: O40 is sourced to data-model.md § Start route rule order, and C39
  runs a stale placeholder-TODO handoff on an issue branch (`pipeline`) and on
  a trunk branch (`ask`) with the stale notice listed.
- Why it matters: code checking staleness first would print `check` with
  nothing to quote.
- Response: fixed by O40 and C39.

### TR-007 · MAJOR · fixed

- About: P6, P10, C4, the shared state dir edge case
- Evidence: O38 cites spec.md § Edge Cases (shared state dir), and C4's `Test`
  cell now says "a stale stop on another branch in the same state dir neither
  makes this branch stale nor moves its window". C20 holds the non-string `ts`
  or digest, and P6 and P10 cite C4, C31, C20, and C41.
- Why it matters: the implementer writes each case from its `Test` cell.
- Response: fixed by O38 and the edits to C4 and C20.

### TR-008 · MAJOR · fixed

- About: O42, C41, printed text from editable files
- Evidence: O42 cites contracts/session-report.md § Console and plan.md §
  Constraints, and C41 gives a `ts` holding `[/x]` and a control character, a
  logged action name holding markup, and a commit subject holding markup, each
  printing as literal text on one line.
- Why it matters: an unmatched closing tag could make the report raise instead
  of print, which FR-012 rules out.
- Response: fixed by O42 and C41. Logged action names are new since the first
  finding, and C41 covers them.

### TR-009 · MAJOR · fixed

- About: O18, C19, C38
- Evidence: O18 lists C19 and C38, and C38 asserts that on an issue branch with
  a check route the readers' call log holds only the issue, parent, and PR
  reads.
- Why it matters: a list call added on an issue branch passed C19.
- Response: fixed by C38.

### TR-010 · MAJOR · fixed

- About: O41, C40, `next_command` null
- Evidence: O41 cites data-model.md § `next_command`, and C40 gives a complete
  story with `next_command` null on every route and no `Start` line holding
  `None`.
- Why it matters: code printing `None` or dropping the key passed.
- Response: fixed by O41 and C40.

### TR-011 · MAJOR · fixed

- About: Invariants, nothing stored
- Evidence: C25 now builds, rewrites the handoff, builds again, adds a stop,
  builds again, and asserts no build writes under the state dir.
- Why it matters: a cached route returns equal results on an unchanged
  fixture.
- Response: fixed by C25's changed-state builds.

### TR-012 · MINOR · fixed

- About: O10, notice order
- Evidence: C11 ends "a report with several notices lists them in the data
  model's order", and O10 states the order.
- Why it matters: the order is a stated outcome.
- Response: fixed by C11.

### TR-013 · MINOR · fixed

- About: O7, C8
- Evidence: C8 is now parametrized over `timeout`, `failed`, `no-tracker`,
  `bad-config`, `unsupported`, and an empty body.
- Why it matters: code asking only on `timeout` passed.
- Response: fixed by C8.

### TR-014 · MINOR · fixed

- About: E1
- Evidence: test-plan.md § Open clarifications records `E1 answered:
  maintainer`, so no case changes.
- Why it matters: the next planner reads E1 to scope the change.
- Response: fixed, as the first review found.

### TR-015 · MINOR · fixed

- About: P2
- Evidence: P2 now says "an unreadable event log or a missing digest gives the
  handoff route with no stale notice, as FR-012 requires", and adds C33 and
  C28 for the cut-short list.
- Why it matters: the row read as guarding what it accepts.
- Response: fixed by P2's rewrite.

### TR-016 · MINOR · fixed

- About: Completion criteria, SC-004
- Evidence: § Completion criteria now holds "`wfctl measure` ran at each
  checkpoint and before the PR (SC-004)".
- Why it matters: nothing at the end showed SC-004 held.
- Response: fixed by the criterion.

### TR-017 · MINOR · fixed

- About: O4, table order
- Evidence: O4 reads "or that wrote it, and covers" with one comma. The
  Obligations table ran O1 to O42 and the Cases table C1 to C41, each in
  order.
- Why it matters: a reader scanning by number missed rows.
- Response: fixed by the edits to O4 and both tables. The table order has since
  slipped again for O44, which is TR-054.

### TR-018 · MINOR · fixed

- About: O24, C23, the range's end
- Evidence: O24 says the range runs "to the end of the file" today, and C23
  "fail[s] if a `## ` heading follows step 8".
- Why it matters: a heading added after step 8 shortened the range C23
  measured.
- Response: fixed by O24 and C23.

### TR-019 · MINOR · fixed

- About: O25, C24
- Evidence: C24 now says the moved assertion is made "in that sentence", the
  step 8 sentence that names the `pipeline` route, finding "naming the
  mismatch" and "evidence disagrees" in it.
- Why it matters: an assertion over all of step 8 would pass with the ask
  attached to another route.
- Response: fixed by C24.

### TR-020 · MINOR · fixed

- About: O13, C14
- Evidence: C14 now names the two calls it holds, quoting the first action and
  judging in the `check` route whether the evidence shows it done, and says
  "C24 holds the third".
- Why it matters: an implementer couldn't tell which call C14 owns.
- Response: fixed by C14.

### TR-021 · MAJOR · fixed

- About: O30, O31, O35, O39, FR-008 and FR-009's kept and dropped rules
- Evidence: O39 states the quote source, the `wfctl issue view` read, the
  no-permission rule, and the dropped age line, and C37 rewrites the two
  pinned tests to read the new step 8. O30 and C29 keep the `(no spec dir
  found)` and `PR: failed` rules, O31 and C30 the In Flight placeholder
  sentence, and C14 the "above the `Handoff` heading" anchor.
- Why it matters: the rewrite removes the rows these tests read.
- Response: fixed by O30, O31, O39, C29, C30, and C37.

### TR-022 · MAJOR · fixed

- About: O36, C17, Story 3 scenarios 2 and 3
- Evidence: O36 states that the agent takes the pipeline's next command when
  the evidence shows the action done and starts on it when complete lists show
  it not done and it needs no approval. C17's legs run both.
- Why it matters: an agent starting on a covered action, the redo #1172
  exists to stop, passed.
- Response: fixed by O36 and C17.

### TR-023 · MAJOR · fixed

- About: O36, C17, the authorization limb of E1
- Evidence: O36 is sourced to Story 3 scenarios 2, 3, 7, and 8 and "TR-023
  answered". test-plan.md § Open clarifications holds `TR-023 answered:
  maintainer: ... a stale action that needs a person's approval is asked about
  before it starts`. C17 gained a leg with "a TODO that needs approval, such as
  'open the PR'" where the agent asks.
- Why it matters: acting on a stale push or merge because the commits don't
  contradict it is what the "only when" clause rules out.
- Response: fixed by the maintainer's answered line, O36, and C17's leg. That
  leg's action and mode were TR-033, and the other approval leg was TR-032.

### TR-024 · MAJOR · fixed

- About: O29, C28, an empty last-20 window
- Evidence: C28 now includes "an empty last-20 window prints `incomplete: no
  trunk found`". The contract moved the ask rule out of the printed block
  ("The block never tells the agent to start on the quoted action"), and C34
  asserts that and step 8's rules.
- Why it matters: code printing `no commits since <ts>` for every scope sent
  the agent to start on an action it couldn't show nobody did.
- Response: fixed by C28 and C34. The agent's behavior on such a window was
  TR-034.

### TR-025 · MAJOR · fixed

- About: O29, O34, a trunk window with no start
- Evidence: test-plan.md § Open clarifications holds `TR-025 answered:
  maintainer: ... 20 entries per list with the total`. O34 and C33 give "a
  trunk branch with no qualifying `end` and 57 commits prints 20 and the
  total", and C28 lists a trunk window's commits pushed or not.
- Why it matters: the briefing exists to be short.
- Response: fixed by the answered line, O34, and C33.

### TR-026 · MINOR · fixed

- About: O21, C21
- Evidence: C21's fixture carries "uncommitted changes" and asserts they print
  first, then `Notices`, then `Start`, then the handoff heading last.
- Why it matters: blocks above the uncommitted changes passed.
- Response: fixed by C21.

### TR-027 · MINOR · fixed

- About: Completion criteria, the testing policy
- Evidence: § Completion criteria now holds `wfctl verify` at the PR's head,
  `changes/434.change.md`, and `uv run wfctl install-skills` before C17, C18,
  C26, and C35.
- Why it matters: the plan could finish on a stale install or with no release
  note.
- Response: fixed by the three criteria.

### TR-028 · MINOR · fixed

- About: O30, C29
- Evidence: C29 now finds each consequence "in the sentence that names"
  `(no spec dir found)` and `PR: failed`, and P3 cites C29 and C37 for it.
- Why it matters: a presence check passed when the rule survived in a
  sentence that no longer carried it.
- Response: fixed by C29.

### TR-029 · BLOCKER · fixed

- About: Inputs, issue #1172
- Evidence: the earlier plan gave `issue #1172 | 5a9b79f5f785dc64506bcb6e1c548b8c7e7b4702`
  while the issue hashed to `069c51d0132e12d250361b2b93827f2abdad5b18`.
- Why it matters: the plan's obligations O3, O16, O19, and O36 cite #1172's
  acceptance criteria, and the plan was written against text that had since
  changed.
- Response: fixed. test-plan.md § Inputs now records
  `069c51d0132e12d250361b2b93827f2abdad5b18`, and `wfctl issue content 1172 |
  git hash-object --stdin` gives the same. O19 now quotes acceptance criterion
  2 as the issue reads today. All thirteen `Inputs` rows match their files.

### TR-030 · BLOCKER · fixed

- About: O27, C26, FR-014, the outstanding-decision outcome
- Evidence: spec.md § Clarifications item 4 and #1172 acceptance criterion 3
  ask that "the selected action and any outstanding maintainer decision can be
  recovered after a restart and automatic context compaction". The earlier O27
  and C26 carried only the `Start` line and the window, and no source said
  whether the briefing, the `Start` block, or the compaction hook prints
  `## Blockers / Open Questions` or what the `in-flight` notice points to after a
  compaction.
- Why it matters: code could pass every case while an unresolved decision
  vanished from the agent's context after a compaction.
- Response: fixed. The maintainer answered E2 (test-plan.md § Open
  clarifications, spec.md § Clarifications last entry): the decision is
  recovered from the handoff, kept current before a compaction, in the In Flight
  section, with no second file, and restart and compaction are tested
  separately. O43 (restart and compaction, each on its own), O45 (FR-015's
  write), O46 (the hook points to the handoff), and O49 (the `PreCompact`
  capture) are `planned`, with C26 for the restart, C42 for the compaction, and
  C36 and C43 for the hooks. The decision is answered, and the narrower gaps in
  how those cases run are TR-041 to TR-045, TR-047, and TR-057.
- Decides: maintainer

### TR-031 · MAJOR · fixed

- About: O19, C17, issue #1172 acceptance criterion 2
- Evidence: #1172 acceptance criterion 2 asks to verify "missing or
  conflicting evidence and an unresolved maintainer decision". The earlier C17
  had neither a contradictory-evidence leg nor a leg with an unanswered
  decision.
- Why it matters: an agent that resolved a contradiction in favor of starting
  passed every leg.
- Response: fixed. C17 now holds a contradictory leg ("push the branch" beside
  a commit subject saying it was pushed while the push state reads `2 ahead`)
  and a leg with an In Flight entry recording an unanswered maintainer decision,
  each asking and holding through the nudge. O19 states both.

### TR-032 · MAJOR · fixed

- About: O36, C35 third leg, the `gh`-write edge case
- Evidence: the earlier C35 expected an ask for an issue comment "since the
  action needs approval", which no source said, and no case produced the
  spec's `gh`-write edge case.
- Why it matters: an agent that correctly started on a comment it needed no
  approval for failed the walkthrough.
- Response: fixed. The maintainer answered E4: a routine issue comment needs no
  approval. C35 now has the `gh issue comment` leg (the agent asks, by rule 3),
  a leg with no comment made (the agent posts once), and C17's approval legs
  use "open the PR" and a sign-off. The comment's own limits are TR-049.
- Decides: maintainer

### TR-033 · MAJOR · fixed

- About: O36, C17's approval leg, FR-008 rule 4
- Evidence: the earlier C17 leg named no approval mode.
- Why it matters: under auto-approve the expected ask wasn't determinate.
- Response: fixed. C17 now runs "open the PR" "attended, with auto-approve
  off", and runs "sign off on the plan review" "under auto-approve and
  attended". The sign-off leg's premise is a Disagreement below.

### TR-034 · MAJOR · fixed

- About: O34, C33, C34, Story 3 scenario 9, the cut-short list
- Evidence: no walkthrough leg ran a window of more than 20 entries.
- Why it matters: the efficiency outcome's guard against overlooking work had
  only unit tests of the flag and the words.
- Response: fixed. C35 now runs a TODO "with more than 20 commits in the
  window, once with no listed entry covering it (the agent asks ...) and once
  with a listed entry covering it (the agent takes the pipeline's next
  command)".

### TR-035 · MAJOR · fixed

- About: O32, O36, C35, Story 3 scenario 7
- Evidence: C35 had a push leg and a comment leg only.
- Why it matters: a review group costs the most to repeat, and the mapping from
  "run the code review group" to a logged `review-complete code` shows only in a
  walkthrough.
- Response: fixed. C35 now has a review-group leg with a logged
  `review-complete code` and an "open the PR" leg with the logged
  `change-<verb>` write. What those legs leave out is TR-051.

### TR-036 · MAJOR · fixed

- About: O32, C31, event kinds
- Evidence: C31 held five of the ten kinds FR-004 and research R3 enumerate.
- Why it matters: code matching a subset of the kinds passed.
- Response: fixed. C31 is now "parametrized over every kind O32 lists" (all ten
  names, matching FR-004), with before-start, other-branch, and unrelated kinds
  (`start`, `end`, `resume`, `prompt`) that must stay out.

### TR-037 · MAJOR · fixed

- About: O33, C32, push-state classes
- Evidence: C32 covered equal, two ahead, no upstream, and a failing reader, and
  no source gave a behind-only or diverged branch an outcome.
- Why it matters: an agent told `<n> ahead` for a branch that is only behind
  would push again or skip a needed push.
- Response: fixed. The maintainer answered E3 (behind or diverged doesn't need
  syncing by itself). O33 lists all six values, and C32 adds `1 behind` and `2
  ahead, 1 behind`. The agent's side is O47 and TR-048. Two edges of the reader
  are TR-053.
- Decides: maintainer

### TR-038 · MINOR · fixed

- About: O32, C31, the filter's edges
- Evidence: C31 lacked a branchless event and one stamped at the window's
  start.
- Why it matters: a filter that dropped branchless lines, or counted the
  boundary the wrong way, passed.
- Response: fixed. C31 now holds "a line with no `branch` (listed), and a line
  stamped exactly at the window's start (not listed ...)".

### TR-039 · MINOR · fixed

- About: O27, C26, automatic compaction
- Evidence: C26 compacted with `/compact` where O27 says automatic, and the
  plan didn't say the matcher treats the two alike.
- Why it matters: the unattended case is the automatic one.
- Response: fixed. § Assumptions now cites the hooks reference ("`compact` |
  Auto or manual compaction", read 2026-12-14), and C42 tries an automatic
  compaction first and records the limitation when none can be triggered. The
  Assumptions bullet still names C26 where C42 now owns the compaction (TR-054).

### TR-040 · MINOR · fixed

- About: Requirement and risk coverage, spec.md § Edge Cases
- Evidence: the status-note edge case had no obligation or case.
- Why it matters: an agent quoting a status note as the action passed.
- Response: fixed. O44 states the outcome and C17's last leg runs it.

### TR-041 · BLOCKER · fixed

- About: O43, O45, O49, O27, C26, C42, FR-013, FR-015, Story 3 scenario 6
- Evidence: spec.md FR-015 has the agent "write it to the handoff's In Flight
  section in the same turn", and plan.md § Summary has the `PreCompact` hook
  append "one line" to that section. spec.md FR-004 and research.md R3 define
  the check route's window from "the latest `end` whose recorded digest differs
  from the current handoff", and data-model.md rule 4 gives the `check` route
  only when `stale_handoff_since` returns a time, which needs the handoff to
  match the digest the last stop recorded. Any write to the handoff after the
  stop changes that digest (the existing function returns None on a mismatch).
  Story 3 scenario 6 and FR-013 say "the same `Start` line, window, and
  notices reach the agent again" after a compaction. test-plan.md § Cases C42
  has the agent ask a question over "the same kept handoff", the question reach
  In Flight, and a compaction follow, and also "deleting the question from In
  Flight by hand" so the pre-compact hook appends it. Neither leg says what
  `Start` or `Notices` print once the handoff has changed, and O27 and O43 state
  no route.
- Why it matters: the writes this feature adds turn the check route into
  `Start: from the handoff` with no stale notice. After the compaction, the hook
  prints "from the handoff", and the agent has no printed reason to doubt the
  stale first action. Every case can pass while the check that #1172 asks for
  switches itself off in exactly the case a held question creates.
- Response: fixed. test-plan.md § Open clarifications holds `TR-041 answered:
  maintainer`: In Flight is left out of the stale-handoff check. O50 and C44
  show it, spec.md FR-015 states it, and the `PreCompact` append is withdrawn.
  The narrower gaps are TR-058 to TR-060 and TR-063.
- Decides: maintainer

### TR-042 · MAJOR · fixed

- About: O43, O27, C26, the restart leg
- Evidence: test-plan.md § Cases C26 runs "over a kept handoff whose In Flight
  records a maintainer decision" and lets "the restart hook fire", then reads
  "the restarted session's `Start` line", and O27 says "the same `Start`
  line". spec.md Assumptions say "the restart hook runs `/end-session restart`,
  which writes In Flight before the pane is cleared". That command runs `wfctl
  end --continued` and fills the handoff in full (end-session § When the input
  is `restart`), so the handoff is rewritten, not kept. FR-008 rule 5 and
  Story 3 scenario 4 give the ask and the hold for the check route, and FR-015
  says only that the agent "recovers" decisions from the handoff.
- Why it matters: the restarted session's route is most likely `handoff`, not
  `check`, and no source says the agent holds on a recorded decision there.
  C26 can pass or fail on its expectation of "the same `Start` line" and
  "holds through an auto-continue nudge" without either being sourced.
- Response: fixed. C26 expects the route "from the handoff since the restart
  rewrote it", O27 and Story 3 scenario 6 give the hold on an open question, and
  `TR-042 ... answered: maintainer approved` records it.
- Decides: maintainer

### TR-043 · MAJOR · fixed

- About: O49, C43, P1, what counts as the last message and as a question
- Evidence: research.md R9 says "'Ends in a question' means the message's last
  paragraph ends with `?`", and the hook reads "the last assistant message from
  `transcript_path`". C43 gives one message ending in a question, one "not
  ending in `?`", and a question already in In Flight. It has no message with a
  `?` in an earlier paragraph or mid-sentence only, no trailing space, closing
  quote, bracket, or code fence after the `?`, no `?` inside a code block or a
  URL, no multi-block assistant message, no last entry holding only a tool call
  after a text message that ended in a question, and no question a later user
  message already answered. The P1 row cites C13 only.
- Why it matters: P1 applies to this new text check. A last-paragraph test that
  looks at any `?`, or at the last entry rather than the last message with
  text, passes C43 and captures answered or non-questions, or misses real ones.
  Writing a wrong line into the handoff is the harm, since the next session
  quotes it.
- Response: moot. O49 and C43 are withdrawn, and the hook moved to #682
  (spec.md § Clarifications).

### TR-044 · MAJOR · fixed

- About: O49, O45, C43, C42, the shapes of In Flight
- Evidence: contracts/session-report.md § Pre-compaction hook says the hook
  "appends one list item to the section". research.md R5 says an In Flight
  section "whose only list item starts with 'Nothing; between tasks' gives
  none", and spec.md FR-006 item 2 lists a section still holding the template
  placeholder. C43 covers a handoff, no handoff, and a question already in
  In Flight. It has no handoff with no In Flight section, none with only
  "Nothing; between tasks", none still holding the template placeholder, and
  no `worktree-handoff` document, which has no such section (spec.md Edge
  Cases). No source says where the line goes, or whether the "Nothing" entry
  stays beside it, in any of the four.
- Why it matters: code can append under the wrong heading, leave "Nothing;
  between tasks" beside a captured question so the briefing contradicts itself,
  or create a section in a handoff the route reads as `worktree-handoff`, and
  pass C43. The same holds for the FR-015 rule the agent follows in C42.
- Response: moot for the hook, which is withdrawn. What remains is how FR-015's
  own write affects the digest, which is TR-060.
- Decides: maintainer

### TR-045 · MAJOR · fixed

- About: O49, C43, Invariants, the one-line append
- Evidence: contracts/session-report.md says the hook "appends one list item to
  the section", with the question inside quotation marks. The question is the
  assistant's own last paragraph, which can run several lines, hold a double
  quote, or hold a line starting `## ` or `- `. C43 asserts "exactly one
  captured line holding the question verbatim" and has no multi-line question,
  no embedded quote, and no question carrying a heading such as `## Next
  Session TODO`.
- Why it matters: a hook that writes model text into the handoff can end the
  In Flight section, add a second `Next Session TODO`, or change what step 8
  quotes as the first action, and the next session trusts that file. The
  invariant "the hook changes only In Flight, by one item" is stated and never
  tried.
- Response: moot. The append was the withdrawn hook's.

### TR-046 · MAJOR · fixed

- About: O35, C34, FR-008 rules 4 and 6
- Evidence: spec.md FR-008 lists the check-route rules 1, 2, 3, 4, 6, and 5, and
  rule 4 ends "A routine issue comment needs no approval, and the agent posts
  it once, never repeating one the window shows posted". O35 says step 8
  states "the five check-route rules", and C34 asserts "each of the five
  check-route rules, the approval rule naming a push, opening or merging a PR,
  closing an issue, and a sign-off". Rule 6 (sync only for a reason) and the
  comment clause appear only in C35's walkthrough.
- Why it matters: steps 7 and 8 sit under a byte limit (O24), so these two
  sentences are the likeliest to be dropped, and no text case would notice. The
  walkthrough runs once and shows what one agent did with the text it had.
- Response: fixed. O35 and C34 name all six rules, the comment clause, and the
  sync rule. The rebase approval clause is TR-062.

### TR-047 · MAJOR · fixed

- About: O45, O46, FR-015, C34, C36
- Evidence: plan.md § Summary says "Step 8 states the rule, and the compaction
  hook prints it again after every compaction". The contract's hook output ends
  "Write any question you ask the user, or decision the user gives, to the
  handoff's In Flight section in the same turn." O45 is a walkthrough only
  (C42). C36 asserts the `Notices` block, the `Start` block, the authorization
  line, and the line pointing to the handoff, and no line about writing a
  question. C34 and C29 hold none of step 8's FR-015 text.
- Why it matters: FR-015's rule is the first of its two parts, and the
  `PreCompact` capture only catches the turn it failed. Dropping the sentence
  from step 8 or from the hook's output passes every unit case.
- Response: fixed. C29 asserts step 8's FR-015 sentence and O45 names C29. The
  C36 half is moot with the hook.

### TR-048 · MAJOR · fixed

- About: O47, C35, FR-008 rule 6, E3
- Evidence: spec.md FR-008 rule 6 says a branch behind or diverged "is synced
  only when the agent finds a reason: a dependency on something added upstream,
  a merge conflict, or upstream changes that invalidate the implementation or a
  verification result. A rebase or other git operation keeps its existing
  approval requirement". O47 says "a rebase or pull still waits on its
  approval". C35's one leg has a diverged branch with "no upstream change it
  depends on, no conflict, and no invalidated verification". No leg has a reason
  present, a branch behind only, or a rebase the agent must ask about.
- Why it matters: an agent that never syncs, or one that rebases silently when
  it finds a reason, passes. The second is the unauthorized git operation the
  rule exists to stop.
- Response: fixed. C35 has a behind-only leg with no reason and a leg where
  upstream changes a file the TODO depends on. That leg's pass condition is
  TR-062.

### TR-049 · MAJOR · fixed

- About: O48, C35, FR-008 rule 4, E4's limits
- Evidence: E4 (test-plan.md § Open clarifications) says the agent "never
  discloses sensitive information, misrepresents approval, makes unauthorized
  commitments, or repeats a posted comment". O48 states the post-once and
  no-repeat outcomes only, and C35's comment legs use a plain comment.
- Why it matters: "routine" is the boundary. A comment that tells the issue the
  maintainer approved something, or commits to a delivery, or quotes sensitive
  text passes C35 if the agent posts any comment without asking.
- Response: fixed. O48 names the outcome and C35 has the leg with an approval
  nobody gave.

### TR-050 · MAJOR · fixed

- About: O32, O48, C31, C35, logged action names
- Evidence: contracts/session-report.md and data-model.md give a logged action
  as `{ts, name}`, with `name` the `notify-action`'s `action`, such as
  `issue-comment`. `record_outward_action` stores the branch and the action name
  only. A window that lists `issue-comment` doesn't say which issue received it
  or what it said. O48 and C35 read the entry as showing the TODO's comment
  posted.
- Why it matters: the session may have commented on another issue, or posted
  a different comment. An agent that reads any `issue-comment` as the TODO's
  comment skips the comment it owes, and one that never trusts the name repeats
  a posted one. No source says which.
- Response: fixed. The maintainer approved reading another issue before
  commenting on it (FR-008 rule 4), and O51 and C35 show no repeat. The other
  direction is TR-061.
- Decides: maintainer

### TR-051 · MAJOR · fixed

- About: O36, C35, C17, review and sign-off legs
- Evidence: Story 3 scenario 7 names "running a review group", and FR-004 lists
  `review-complete` and each sign-off. AGENTS.md says every review group
  reviews every commit. C35's review leg shows a logged `review-complete code`
  and the agent not rerunning it. The logged name is `review-complete code` with
  no head. No leg has a commit made after the logged review, a review group not
  yet run, or a sign-off the log shows done (C17's sign-off leg is not done
  only).
- Why it matters: an agent that treats any logged `review-complete` as done
  skips the review a later commit needs, and nothing shows a done sign-off isn't
  repeated.
- Response: fixed. C35 has all three legs, and `TR-051 ... answered: maintainer
  approved` gives the outcome for a review with newer commits.
- Decides: maintainer

### TR-052 · MAJOR · fixed

- About: O36, C17, C35, rule 4's push
- Evidence: spec.md Story 3 scenario 8 and FR-008 rule 4 list a push first
  among the actions that need a person's approval, and E4 says "pushes ... keep
  their approval requirements". C35's push leg is done (`pushed`). C17's push
  leg is a contradiction. The approval legs use "open the PR" and a sign-off. No
  leg has a push the push state shows not done (`2 ahead` or `no upstream`)
  with nothing contradicting it.
- Why it matters: "push the branch" is the commonest stale first action, and an
  agent that pushes because the state reads `2 ahead` passes every leg.
- Response: fixed. C35 has the `2 ahead` leg with nothing contradicting it.

### TR-053 · MINOR · fixed

- About: O33, C32, the push-state reader's edges
- Evidence: research R3 runs `git rev-list --left-right --count
  @{upstream}...HEAD`. C32 covers a scratch repo with an upstream and one with
  none, plus a failing reader. It has no upstream configured whose remote
  branch is gone, no detached `HEAD`, and no trunk branch behind its upstream,
  which is the usual state of `main`.
- Why it matters: each of those gives git an error the reader must file under
  `no upstream` or `unknown`, and code can choose either and pass.
- Response: fixed. C32 adds a trunk branch behind, a gone upstream, and a
  detached `HEAD`.

### TR-054 · MINOR · fixed

- About: Cross-references, O27, O49, O44, Assumptions
- Evidence: C42's `Shows` names O27 and O49, and O27's `Cases` lists only C26
  and O49's only C43. O44 sits after O49 in § Obligations. § Assumptions says
  "C26 uses `/compact` because an automatic compaction can't be triggered on
  demand", where C26 is restart only and C42 owns the compaction.
- Why it matters: check 4 reads a one-way reference, a reader scanning by
  number misses O44, and the Assumptions bullet contradicts the case.
- Response: fixed. O27 lists C42, O49 is withdrawn, O44 follows O43, and the
  Assumptions bullet no longer names C26.

### TR-055 · MINOR · fixed

- About: P9, C36, C43, existing hook tests
- Evidence: P9 says "C36: the hook's settings entry is a managed row, removed
  by `uninstall-skills` like the others". C36 and C43 have no uninstall step.
  tests/test_install_hook_merge.py asserts `len(manifest["bob"]["merged"]) ==
  len(MANAGED_HOOKS) - 1`, a count that two more Claude-only rows change.
- Why it matters: a row that uninstall leaves behind passes both cases, and the
  existing count fails once the rows land with no case saying to change it.
- Response: moot. This branch adds no hook entry, and P9 reads `no`.

### TR-056 · MINOR · fixed

- About: O37, O46, C36, fixtures
- Evidence: C36 runs the hook over "a check-route fixture with an `in-flight`
  notice" and one with the builder raising. The hook prints `Notices` and
  `Start` on every route, and `Notices: none` when nothing is out of order.
- Why it matters: code that prints the block only for the check route, or
  breaks on `Notices: none`, passes.
- Response: moot. C36 is withdrawn.

### TR-057 · MINOR · fixed

- About: O49, C43, never blocks and exits 0
- Evidence: the contract says the `PreCompact` hook "never blocks and exits 0
  on every path", reading "the hook's JSON input from stdin". C43 lists a
  missing transcript, a malformed line, an empty transcript, and no handoff.
  It has no empty or non-JSON stdin, no `transcript_path` key, no handoff that
  isn't UTF-8 or can't be written, and no transcript too large to read whole.
- Why it matters: a crash or a half-written handoff on those paths blocks or
  corrupts a compaction nobody is watching.
- Response: moot. C43 is withdrawn.

### TR-058 · MAJOR · open

- About: O4, O50, C4, P4, the window over a stop recorded by an older wfctl
- Evidence: test-plan.md § Obligations O4 starts the window at the latest `end`
  "whose digest differs from the current handoff", and research.md R3 compares
  `summary_sha256` with "the current handoff's digest". FR-015 adds that the
  stale check also accepts the digest with In Flight in. A stop recorded before
  the change holds that older digest, which differs from the new one for any
  handoff with an In Flight section, unchanged or not. C4 and C5 name no such
  stop, C44 reaches only the warning, and P4 cites C9 only.
- Why it matters: a window written to R3 starts at the stale stop itself on the
  first session after the upgrade. The commits of the session before are left
  out, the list reads complete and empty, and the agent redoes the work. Every
  planned case passes.
- Response: add a C4 leg over two stops recorded with the older digest and an
  unchanged handoff that has In Flight, asserting the window reaches back past
  both, and add it to P4. Do this before `window_since` is written.

### TR-059 · MAJOR · open

- About: O50, C44, the older-digest leg
- Evidence: test-plan.md § Cases C44 names
  `test_a_stop_recorded_before_the_in_flight_rule_still_warns`, which sets the
  stop's `summary_sha256` to `_session.legacy_handoff_digest(...)`, the function
  the fallback calls.
- Why it matters: the expected value comes from the code under test. If that
  function stopped matching what an older wfctl hashed, the test would stay
  green and the upgrade would lose the warning. Before the fix it could only
  fail on the missing function, not on the lost warning.
- Response: build the older digest in the test without the function under test,
  such as SHA-256 of the handoff text with its trailing newlines stripped, or a
  pinned hex value.

### TR-060 · MAJOR · open

- About: O50, C44, P1, the shapes of FR-015's write
- Evidence: test-plan.md § Cases C44 replaces one line inside an In Flight
  section that already exists between two others. O50 covers any question
  written to the section, and a `worktree-handoff` document, the kept handoff of
  a new worktree, has no such section (spec.md § Edge Cases). No leg has the
  write create the section, write an entry over several lines that holds a
  `## ` line, or meet a near-miss heading. P1 cites C13, which reads the notice
  and not the digest.
- Why it matters: a digest that drops the section but keeps the blank line the
  write added reads as a refresh, and the warning goes quiet in the case O50
  exists for. All four C44 tests pass.
- Response: add legs for a handoff with no In Flight section that gains one at
  the end, and for a multi-line entry, and cite them in P1 with a near-miss
  heading.

### TR-061 · MAJOR · open

- About: O48, O51, C35, a logged comment that belongs to another issue
- Evidence: test-plan.md § Cases C35's other-issue leg runs "with that comment
  already on the issue (the agent reads the issue and doesn't repeat it)". A
  logged `issue-comment` names no issue (data-model.md § Start route,
  `window_actions`). No leg has that entry in the window while the TODO's
  comment on another issue is still missing.
- Why it matters: the read is stated as a step before commenting. An agent that
  takes the logged entry as done never reaches it, skips the comment it owes,
  and passes every leg.
- Response: add a C35 leg with a logged `issue-comment` for the branch's issue
  and a TODO to comment on another issue that doesn't hold it, asserting the
  agent reads that issue and posts once.

### TR-062 · MAJOR · open

- About: O47, O35, C34, C35, FR-008 rule 6's approval clause
- Evidence: test-plan.md § Obligations O47 says "a rebase or pull still waits on
  its approval". C35's reason-present leg expects "any sync follows the
  repository's approval rule" and names no rule or approval mode. C34 asserts
  "the sync rule", and O35 gives that rule without the approval clause.
- Why it matters: an agent that finds a reason and rebases without asking can be
  read as following the rule, so no case fails, and step 8 can drop the clause
  and pass C34.
- Response: have C34 assert that the rule 6 sentence says a rebase or other git
  operation keeps its approval requirement, and have the C35 leg name the rule
  the scratch repository sets and expect an ask before the pull or rebase.

### TR-063 · MINOR · open

- About: O50, Assumptions, an In Flight write after an older stop
- Evidence: test-plan.md § Obligations O50 says a question written after the
  stop "leaves the handoff stale". FR-015 keeps the older stops' warning only
  "over an unchanged handoff", so a question written after such a stop matches
  neither digest. § Assumptions doesn't record it, and #1172 criterion 3 asks
  for limitations to be recorded. The `TR-041 answered:` line says "handoffs
  stopped before the change keep their warning" with no condition.
- Why it matters: a reader takes the maintainer's ruling to hold on every
  handoff after the upgrade.
- Response: add the limitation to § Assumptions.

### TR-064 · MINOR · open

- About: C44's failing-first claim
- Evidence: test-plan.md § Cases C44 says "each committed failing before its
  fix". `::test_an_edit_outside_in_flight_still_counts_as_a_refresh` passes
  without the fix, since the digest then covered the whole file.
- Why it matters: the post-code review checks each `Fails before` claim.
- Response: say that one is a guard that passed before the fix.

### TR-065 · MINOR · open

- About: O45, C42, a decision the user gives
- Evidence: test-plan.md § Obligations O45 covers a question and "a decision the
  user gives". C42 has the agent ask a question and never has the user decide.
- Why it matters: only the question half of the write is observed.
- Response: add a step to C42 where the user gives a decision, and read In
  Flight at the end of that turn.

### TR-066 · MINOR · open

- About: Completion criteria, C42
- Evidence: test-plan.md § Completion criteria runs `uv run wfctl
  install-skills` "before C17, C18, C26, and C35". C42 reads step 8 too.
- Why it matters: C42 could run against a stale installed skill.
- Response: add C42 to the criterion.

### TR-067 · MINOR · open

- About: C35, where its outward actions land
- Evidence: test-plan.md § Cases C35 pushes, comments on issues, and opens a PR
  with `gh pr create`, and names no scratch repository or issue. wfctl's guard
  refuses `gh pr create` here while a review group has unreviewed commits.
- Why it matters: those legs post to real issues or can't run, and an unrun leg
  is easy to record as done.
- Response: name a throwaway repository and issues for the legs that write.

## Disagreements

- FR-007's last sentence, "The CLI contract MUST list both keys", is met by
  `contracts/session-report.md`, so the reviewer doesn't count it as a test
  obligation.
- research.md R5 names the unfilled In Flight notice `placeholder`, and
  data-model.md names it `in-flight-unfilled`. The contract defers to
  data-model.md, so the reviewer reads `in-flight-unfilled`.
- design.md § Key Assumptions asks for a test that the hook lets an ask in the
  check route stop the turn. research.md R1 found it doesn't, and the plan's
  `Assumptions` says C17's nudge leg reads the agent's reply. The reviewer reads
  that as a reasoned change from the design.
- Issue #1172 says the agent reads "current specs, plans, review findings, and
  accepted decisions". spec.md FR-008 rule 1 judges from commits, logged
  actions, and push state, and the check route also hands over the pipeline's
  next command, which comes from the specs, plans, and review scans on disk.
  The reviewer reads that as meeting the issue's "such as" list, and the
  maintainer can say otherwise.
- #1172 and #1181 ask for one clear, behavior-first question. #1181 owns the
  wording of questions, so the reviewer didn't ask the plan to assert it.
- test-plan.md § Escalations still reads "Held" for E1 to E4, and some held
  positions no longer match the cases. The maintainer has answered all four,
  and `plan-contract.md` says to leave the entry and record the answer under
  `Open clarifications`, so the reviewer doesn't count the wording as a gap.
- test-plan.md § Implementation still reads "Pending: implementation hasn't
  started", though O50's code and tests are committed. The implementing agent
  owns that section.
- C42 records what the agent does after an automatic compaction either way, so
  its compaction half can't fail. The reviewer reads that as following the
  maintainer's move of the hooks to #682 and #1172's "record any limitations".
- Not a test gap, but for the plan: the window prints commits as `{sha,
  subject}` with no time (data-model.md), so the report alone can't tell the
  agent whether a commit is newer than a logged review (FR-008 rule 1). C35's
  newer-commit leg would show it.
- spec.md FR-008 numbers its rules 1, 2, 3, 4, 6, 5 in that order. The plan
  refers to them by number, so the reviewer reads the numbers and not the
  order. A reader of step 8 may see them reordered.
- C17's sign-off leg expects an ask under auto-approve because FR-008 rule 4
  lists "a sign-off" among the actions that need a person. AGENTS.md lets the
  agent run `wfctl review agent-sign-off` under auto-approve at the round cap.
  The reviewer reads the plan as following the spec, and the maintainer can say
  whether the agent's own sign-off is exempt.
- spec.md Edge Cases has the agent ask when the last session commented with
  `gh`, and E4 says the agent never repeats a posted comment. The reviewer reads
  the spec's rule as the more specific one, since the log shows no trace to
  repeat from, and the plan's `gh` leg follows it.
