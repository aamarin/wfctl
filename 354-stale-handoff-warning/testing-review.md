# Testing review: The next session says when the handoff wasn't refreshed

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 83e1e9771e8ccd209cc8a5fd6ea16f3f86517f22 | test plan |
| design.md | c64689af2450e2b174764e6e62ff114d33e9fc6a | design |
| spec.md | 015df6c3cf1dfa07411f12d650fbde953b5dfdfe | requirements |
| plan.md | e704ffd359882c9d9b1084dae3f2512e308ec686 | plan |
| research.md | d669df811f3387242c736cef799337d87886d67a | research |
| data-model.md | 4428eea3273f9531bd5d8f7b11d48ed5558b4fd3 | data model |
| quickstart.md | f5438f2b0c03736bfe5e1b8a59517a2b22c3f98f | walkthrough source |
| contracts/cli.md | bbcb2513a244b2f5f64ed6c5ff9307592216a9a5 | CLI contract |
| docs/architecture/design/354-end-records-the-handoff-hash.md | 809beb017d12a17df6f83ca33075d45d93b53a0b | design record |
| issue #354 | 258af5ee25e74704aa24212018bbfdb6e82fb1e9 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity matches the plan's `Inputs` table. The cross-references hold in both directions for
O1 to O20 and C1 to C31, and every case the `Failure families` rows name
exists. No
cut heading sits above `Completion criteria`. The `reused` cases name tests
that exist, as the earlier review confirmed, and the plan doesn't change them.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of f0968f31cd4e7cf36d6565970353d52dac7b17de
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
- Evidence: the earlier plan marked C26 `yes` though the code before the change
  already passes it, and left C22 blank with no reason though it calls a new
  function.
- Why it matters: the criteria couldn't be met for C26, and a reader of the
  Policy sentence would expect C22 to pass before.
- Response: fixed. C26's cell is blank, and Policy says C22's cell is blank
  because its failure before the change would be a missing name, not evidence
  about behavior. The same gap for the new C29 is TR-015.

### TR-011 · MINOR · fixed

- About: O17, O18
- Evidence: the earlier O17 and O18 cited data-model.md conditions that
  spec.md FR-005 didn't list as quiet cases.
- Why it matters: a test written from O17 or O18 pinned a quiet case that
  FR-003 read literally said must warn.
- Response: fixed. spec.md FR-005 lists an empty or whitespace-only handoff and
  a placeholder `Next Session TODO`, US2 scenarios 5 and 6 state them, and O17
  and O18 cite FR-005 and those scenarios.

### TR-012 · MAJOR · fixed

- About: O19, C28, O3, FR-002
- Evidence: the earlier spec.md FR-002 and data-model.md § Handoff digest step
  1 dropped everything below the first restart heading, which contradicted
  O19 and the design record's amended Decision.
- Why it matters: code written from the spec or the data model would fail
  C28, and a reader of the spec would learn a rule the tests contradict.
- Response: fixed. spec.md FR-002 now drops only the headings "at the end of
  the file" and says "A note an earlier session left above other text stays
  in the hash", and data-model.md step 1 walks back from the end and says "A
  note with other text below it stays." The `Inputs` ids for both match the
  files.

### TR-013 · MAJOR · fixed

- About: O19, C28, C29, P1
- Evidence: the earlier plan had no case combining a note left higher up, a
  refresh below it, and a new restart note at the end.
- Why it matters: a digest cutting at the first heading whenever the file ends
  in a note passed every case and gave a restarted session no warning.
- Response: fixed by C31, under O19 and P1, which runs `end` over a handoff
  holding an old note with a refresh below it, appends a new note through the
  restart's amend, and expects `start` to print the stale line.

### TR-014 · MINOR · fixed

- About: O20, C30
- Evidence: the earlier O20 said a newline "prints as written on the one stale
  line", which can't both hold.
- Why it matters: a reader of O20 couldn't tell how the newline is shown.
- Response: fixed. O20 now says the value prints on the one stale line,
  "markup as literal text and a newline escaped as `\n`". Where that form
  comes from is TR-016.

### TR-015 · MINOR · fixed

- About: C29, Policy
- Evidence: the earlier Policy explained C22's blank `Fails before` cell and
  not C29's, though C29 also calls a function the change adds.
- Why it matters: the Policy sentence promised C29 passes before the change.
- Response: fixed. Policy now says C29 and C31 "are blank because they show
  behavior the review fixes keep", that C29 calls `handoff_digest`, which the
  change adds, and that C31 passes on the code before the fix.

### TR-016 · BLOCKER · fixed

- About: O20, C30, P10
- Evidence: the earlier O20 expected "a newline escaped as `\n`", a form
  neither FR-004 nor contracts/cli.md states.
- Why it matters: a test written from O20 would have pinned a rendering no
  source decided.
- Response: fixed. O20 now reads "prints on the one stale line, with markup as
  literal text, and `start` exits 0", which names no form for the newline and
  matches what C30 checks. The P10 row's leftover wording was TR-017.

### TR-017 · MINOR · fixed

- About: P10, C27, C30
- Evidence: test-plan.md § Failure families P10 still says "C27, C30: a
  timestamp with markup or a newline in it prints as written on one line".
  O20 no longer says "as written", and a value holding a newline can't print
  as written and stay on one line, the contradiction TR-014 closed in O20.
- Why it matters: the P10 row describes C30 with wording O20 dropped, so a
  reader of the families table gets the self-contradicting outcome back.
  The cases' tests are unaffected.
- Response: fixed. The P10 row's C27, C30 clause now reads "a timestamp with
  markup or a newline in it prints on the one stale line, with markup as
  literal text", which matches O20 and names no form for the newline. The
  re-review found no other change to the planned part's meaning and no new
  gap.

## Disagreements

None.
