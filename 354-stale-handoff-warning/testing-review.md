# Testing review: The next session says when the handoff wasn't refreshed

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 8bf4c1106cd6a33ba8c5d5cb253f386b83d7e538 | test plan |
| design.md | c64689af2450e2b174764e6e62ff114d33e9fc6a | design |
| spec.md | 068131ce564a4a9492b7c4de4e76bb6e6c0eed01 | requirements |
| plan.md | e704ffd359882c9d9b1084dae3f2512e308ec686 | plan |
| research.md | d669df811f3387242c736cef799337d87886d67a | research |
| data-model.md | 3779a6ad2457a30d6691932b89a17f649e03a566 | data model |
| quickstart.md | f5438f2b0c03736bfe5e1b8a59517a2b22c3f98f | walkthrough source |
| contracts/cli.md | bbcb2513a244b2f5f64ed6c5ff9307592216a9a5 | CLI contract |
| docs/architecture/design/354-end-records-the-handoff-hash.md | e2d3b4f6c7b6c7aba177d6db949439029c9ba4f2 | design record |
| issue #354 | 258af5ee25e74704aa24212018bbfdb6e82fb1e9 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity matches the plan's `Inputs` table. The cross-references hold in
both directions for O1 to O18 and C1 to C26. The `reused` cases name tests that
exist: `test_a_handoff_already_on_disk_is_kept_under_either_kind` and
`test_the_two_closing_lines_agree_on_everything_after_the_dash` in
`tests/test_session_stopped_not_finished.py`, and
`test_a_push_recorded_after_the_handoff_is_folded_in_before_the_clear` in
`tests/test_restart_hook_cli.py`.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of bab3e04e94e1051776b0f5008883ce786662ffa8
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: O1, FR-004, contracts/cli.md § `wfctl start`
- Evidence: the earlier plan had no case for FR-004's wording, the
  no-authorship rule, or the line's order after In Flight.
- Why it matters: code could print "you didn't refresh this" or put the line
  first and pass every case.
- Response: fixed by O15 and C18, which assert the line as the contract gives
  it, with no "wrote" or "written by", after the In Flight line.

### TR-002 · MAJOR · fixed

- About: O12, C13, Assumptions, P7, P11
- Evidence: the earlier C13 never ran `/start-session`.
- Why it matters: the assumption carrying the warning to the user rested on a
  case that never ran the skill.
- Response: fixed. C13 now runs `/start-session` after the unrefreshed stop and
  states the outcome for each half, and O12's outcome says the skill reports
  the line.

### TR-003 · MAJOR · fixed

- About: O11, FR-009
- Evidence: the earlier cases covered only another branch's stop.
- Why it matters: code that scans for any matching stop could pass.
- Response: fixed by C19 and O11's reworded outcome. C19 refreshes between two
  stops, expects no line, then stops a third time and expects the line with the
  third stop's timestamp.

### TR-004 · MAJOR · fixed

- About: O6, C6, P10
- Evidence: the earlier C6 covered a missing hash only.
- Why it matters: a mistyped field could raise in the reader or warn.
- Response: fixed by C20, which covers a numeric hash, a missing
  `summary_written`, and the string `"false"`. O6's outcome names each.

### TR-005 · MAJOR · fixed

- About: O13, C14
- Evidence: the earlier C14 named a whole file with fragment assertions.
- Why it matters: `end` could print an extra line and still pass.
- Response: fixed. C14 names two tests that exist, and C21 pins the complete
  output of `end` over a kept handoff.

### TR-006 · MINOR · fixed

- About: O3, C3
- Evidence: the earlier C3 could have run the amend with no late event.
- Why it matters: the amend would be a no-op.
- Response: fixed. C3 appends a `notify-action` event and checks the file now
  carries the restart's section.

### TR-007 · MINOR · fixed

- About: Policy, Cases
- Evidence: the earlier Policy sentence said every new case fails first.
- Why it matters: the sentence promised more than the criteria check.
- Response: fixed. Policy now says a blank cell marks a quiet state or kept
  behavior that passes before the change. A narrower mismatch in the marks
  themselves is TR-010.

### TR-008 · MINOR · fixed

- About: C1, C5, C7, C8, C16
- Evidence: the earlier plan left the starting log, a missing log, a branchless
  stop, and C7's two inputs unspecified.
- Why it matters: the first `start` on a fresh worktree has no log.
- Response: fixed. Policy states the log each integration case builds, C22 covers
  no `events.jsonl`, C16 includes a stop with no `branch` key, and C7 and C23
  split the missing file from invalid UTF-8.

### TR-009 · MINOR · fixed

- About: O13, FR-008
- Evidence: the earlier plan had no reused case for the restart's amend.
- Why it matters: moving the heading to a constant could change the amend's
  bytes unnoticed.
- Response: fixed by O16 and C24, which names an existing test.

### TR-010 · MINOR · fixed

- About: C26, C22, Policy, Completion criteria
- Evidence: test-plan.md § Policy says a blank `Fails before` cell marks a case
  that "passes on the code before the change", and § Completion criteria needs
  each `yes` case "seen failing before its code". C26 is marked `yes`, but it
  checks that `start` prints the In Flight line and no stale line, which the
  code before the change already does. C22 is blank, but it calls
  `stale_handoff_since`, which doesn't exist before the change.
- Why it matters: the criteria can't be met for C26, and a reader of the Policy
  sentence would expect C22 to pass before.
- Response: fixed. C26's cell is now blank, and Policy says C22's cell is blank
  because its failure before the change would be a missing name, not evidence
  about behavior.

### TR-011 · MINOR · fixed

- About: O17, O18
- Evidence: test-plan.md § Obligations O17 and O18 cite data-model.md §
  Staleness conditions 5 and 6, and O18 also cites design.md state 4. spec.md
  FR-003 says `start` MUST print the line when the last stop kept a handoff
  whose hash matches, and FR-005's list of quiet cases names neither an empty
  handoff nor a scaffold the last `end` kept.
- Why it matters: a test written from O17 or O18 pins a quiet case that FR-003
  read literally says must warn, so the spec and the data model disagree.
- Response: fixed. spec.md FR-005 now lists an empty or whitespace-only handoff
  and a placeholder `Next Session TODO` as quiet cases, US2 scenarios 5 and 6
  state them, and O17 and O18 cite FR-005 and those scenarios.

## Disagreements

None.
