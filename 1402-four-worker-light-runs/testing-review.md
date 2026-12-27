# Testing review: Run light-run selections of more than one test file on four workers

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 4fa25208b778e09a4139928314a70feef1b9a3c5 | test plan |
| agreed-scope.md | 835b24547d907f2c0a86bd90ab726857b0f94891 | issue #1402's agreed scope |
| measurements.md | 833fffc7fe931121e84370324684ecffc1aebb0a | timings and the rule for choosing the size |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/light-verify-between-review-rounds.md | f2306063e3703162636bdb6a71e999dc146e9f67 | record |
| .workmux/PROMPT-1402-four-worker-light-runs.md | 994b9120cda3c35cd9755cf68567ceb33a8727a9 | handoff with the maintainer's requirements |
| exceptions/spec.md | 4c78b2f57f9f16cb677f60807aac0d7d07efcd77 | no-spec reason |

Every identity in the plan's `Inputs` table matches the file on disk, and the
live issue still matches `agreed-scope.md`.

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of ed75865c270c5dc712a9ce52a8417f5bfca390d9 after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O9; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria. The size table in measurements.md was recomputed from the implementing session's raw timings and past-run data, and it matches.

## Findings

### TR-001 · BLOCKER · fixed

- About: O1, O2, O6, O7, C1, C6
- Evidence: test-plan.md § Obligations O1 called two test files "the smallest
  above the size", while no section of test-plan.md gave a result or the rule
  that turns results into a size.
- Why it matters: C1 and C2 would pass at any size the script and the tests
  agree on, so nothing would fail if the measurements contradicted the size.
- Response: fixed. measurements.md gives the results, the rule, and what two
  files gets wrong. O9 requires the script's size to be the one the rule gives,
  C6 applies the rule, and a completion criterion checks the match. The plan
  also says that C1, C2, and C7 move with the size. TR-008 and TR-009 cover what
  remains.

### TR-002 · MAJOR · fixed

- About: P3, O6, C6
- Evidence: test-plan.md § Cases C6 said only "real past selections", so it
  didn't ask for the ones where the file count and the time disagree, and
  test-plan.md § Failure families marked P3 `no`.
- Why it matters: a slow single file stays on one worker, and quick files just
  above the size pay for the workers without saving time.
- Response: fixed. C6 now times both kinds, and measurements.md reports what the
  file count costs in each direction. The P3 row still reads `no`, which TR-010
  covers.

### TR-003 · MAJOR · open

- About: O6, C6, Completion criteria
- Evidence: item 6 of the maintainer's requirements says to "report
  before-and-after measurements beside the current estimates before you ask for
  PR approval". test-plan.md § Obligations still has no row that cites item 6,
  and test-plan.md § Completion criteria still puts C6's table only in the PR
  body, which comes after that approval. The handoff also says to tell the
  maintainer if four workers makes runs slower under contention, and no
  obligation or criterion does that.
- Why it matters: every case could pass without the maintainer seeing the
  estimates or the slower runs before being asked to approve the PR. The
  content now exists, since measurements.md compares the results with the
  estimates and C6 states how many workers the neighboring runs use. Only the
  report itself is missing from the plan.
- Response: add an obligation for item 6, and a completion criterion that the
  maintainer gets the comparison and the slower overlapping runs before being
  asked to approve the PR.

### TR-004 · MAJOR · fixed

- About: O6, C6
- Evidence: test-plan.md § Obligations O6 listed no startup overhead, which item
  4 of the maintainer's requirements asks for, and no other part of the plan
  gave it.
- Why it matters: startup overhead is what makes a small selection slower on
  four workers, so it's the figure that explains the size.
- Response: fixed. measurements.md, now an input, reports it on its own line as
  2 - 3 seconds, about 12 seconds of CPU time, and 145 MB of memory. O6's text
  still leaves it out, which TR-010 covers.

### TR-005 · MINOR · open

- About: O4, C5
- Evidence: test-plan.md § Obligations O4 says "the files each change selects
  stay the same", and its only case for that is still C5, which covers a changed
  module. The script has other selection rules, such as the ones for a skill, a
  test file, and a live scenario.
- Why it matters: C5 alone would pass if another rule's selection changed. The
  existing `--dry-run` tests in `tests/test_changed_tests.py` cover those
  rules, but the plan doesn't rely on them by name.
- Response: have C5, or a completion criterion, name every existing `--dry-run`
  test in that file and require that they pass with their expected selections
  unedited.

### TR-006 · MINOR · open

- About: O5, C4
- Evidence: test-plan.md § Cases C4 still says "two selected files run on four
  workers, one test fails, and the script exits 1 and names it". It doesn't say
  the test checks that four workers ran.
- Why it matters: a failing test also exits 1 and is named on one worker, so C4
  could pass without showing O5's condition.
- Response: have C4 also check that the tests ran on pytest's workers, such as
  by having the scratch tests report the worker they ran on.

### TR-007 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria still says "C7 ran at the final
  commit of the script", not that it showed the commands O8 expects. The section
  also names none of the checks the testing policy requires.
- Why it matters: a C7 run that showed the wrong command would still meet the
  criterion.
- Response: require C7 to show one worker for one file and four for two, and add
  the full `wfctl verify`. The earlier request to cover AC3's outcome with no
  code change no longer applies, since measurements.md shows four workers saving
  time short of the full suite.

### TR-008 · MAJOR · open

- About: O9, C6, measurements.md § Choosing the size
- Evidence: test-plan.md § Obligations O9 says the rule "gives two files".
  measurements.md applies the rule only to timings taken alone. It also reports
  that small selections get slower when three light runs overlap on four
  workers, but it doesn't say what the rule gives then. The handoff says to tell
  the maintainer about such a slowdown "rather than picking a size that hides
  it".
- Why it matters: the rule gives a larger size when runs overlap. This review
  fitted the same kind of model to the overlapping results, from all three runs
  on one worker to all three on four, which gives 9.9 + 0.63 × `t`. Over the
  same 610 past light runs, sizes from one file to six then save 30.7 - 31.5% of
  the time, which the rule treats as a tie. Its tie-break favors six files, the
  largest size checked, with 76 runs losing over 5 seconds against 159 at two
  files. At two files, 254 of the 610 would be slower than today, by up to 9.5
  seconds, while measurements.md reports only the 85 and 4 seconds from the
  timings taken alone. The overlapping figures come from six selections with
  neighbors that never stopped, so they show the worst case. O9 and C6 would
  pass without anyone seeing that the choice depends on overlap.
- Response: add the overlapping result to measurements.md beside the current
  table, and say why the size follows the timings taken alone, or change the
  size. Include it in the report TR-003 asks for. Two files can still be the
  right size, since the time saved is nearly the same at every size.

### TR-009 · MINOR · open

- About: O9
- Evidence: test-plan.md § Obligations O9 says the rule takes the size that
  saves the most time, breaks a near tie by the fewest runs losing over 5
  seconds, "and it gives two files". By that wording, the table in
  measurements.md gives one file, with 58.2% saved and no run losing over 5
  seconds. measurements.md rules out one file because AC2 asks for a selection
  below the size, and O9 leaves that condition out.
- Why it matters: someone who applies O9 as written in C6 gets a different size
  from the script's. It also hides that AC2, not the timings, is what rules out
  four workers for every selection.
- Response: add the condition to O9, and mention it in the report TR-003 asks
  for.

### TR-010 · MINOR · open

- About: P3, O6
- Evidence: test-plan.md § Failure families still marks P3 `no`, with a reason
  that names C6 as the check. test-plan.md § Obligations O6 still lists what gets
  recorded without startup overhead, although measurements.md reports it.
- Why it matters: the two rows no longer match the work. A reader would conclude
  that P3 has no case, and a repeat of C6 could leave out startup overhead and
  still meet O6.
- Response: give P3 the case C6, and add startup overhead to O6's outcome.

## Disagreements

- `exceptions/spec.md` opens with "No behavior change", while the plan's
  `Policy` section treats the change as one that needs a failing test first.
  This review doesn't count that as a contradiction, since the reason also says
  "only the number of pytest workers changes", which is what O1 shows. Whether
  the reason is right isn't this review's question.
