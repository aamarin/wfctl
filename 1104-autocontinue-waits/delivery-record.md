# Delivery record: #1104 / PR #1235

This is the final record for #1104, written on 2026-12-15 after the merge. The figures are in `measurement.md` beside it, and this file holds what that measurement doesn't. Each fact says whether it was measured, inferred, or is missing. Missing is never zero.

## Final commit and review coverage

Measured:

- PR #1235 merged at 2026-12-15T21:35:04Z as e123e72e. Its final commit is fc458ae7af08adc17f3bee03e3c46e50e4669825.
- The last code review covered commits through 14acfca5, and the last security review covered commits through d29d5f8b. These are the final commits a reviewer group read.
- The maintainer signed off at fc458ae7 on 2026-12-15T18:50:18Z. The sign-off covers six commits that neither group read: 955703fc, aa753c62, 7095c97d, deba124b, 5c0e7ed3, and fc458ae7. It also covers eda4735d, 928e959a, and 14acfca5, which security didn't read.
- The full verify passed at fc458ae7 on 2026-12-15T19:00:53Z, with 10,474 tests. Pre-open found nothing there.

## Reviewer settings

Measured:

- `security` and `code` each had two Claude reviewers, requested as Opus. Codex was set to 0 for both groups.
- Each group ran 4 times, which is the cap. Runs 3 and 4 were authorized by the maintainer.
- CodeRabbit reviewed the PR once and left 4 minor comments. Codex's own PR review didn't run, because of its usage limit.

Missing: the model each reviewer ran as isn't linked to its report. Every measured call used `claude-opus-5-5`, so the reviewers most likely did too (inferred).

## Skill version

Measured:

- The final bundle is wfctl 0.32.0 from this branch, with content hash c68b3a5f78daf0bbe497caf4397f9e48a7544a988afd5ba3635658cc6499df6f. It's the same for the base and claude layers.
- The branch edits skills, so 13 bundles were installed during the work and the 11 reviews (8 code and security, 3 plan) ran under 6 of them. The reviews didn't all use the final bundle.
- The hooks in the live session ran from the installed wfctl, which is 0.33.0 without this fix.

## Exceptions

1. Test case C39 has no failing-test commit before its code. Commit 13066a44 holds both. The maintainer accepted this for this delivery only, and the testing policy doesn't change. The review record still lists that finding as unverified.
2. Three other findings weren't fixed. Two are recorded as accepted (code/002/c1/3 and code/003/c2/2), and one was deferred to #1229 (code/003/c2/5).
3. The maintainer's sign-off stands in for a review of the commits listed above.
4. The design record `1104-prompt-event-marks-replies` merged as `proposed`. No rule holds a merge for a level 3 record.

## Open obligations

| Item | Issue |
| --- | --- |
| Hold a run that only waits on another PR | #1233 |
| Close a question on every reply, including a missing reply hook and a reply that lands while the question is being marked as shown | #1236 |
| Leave a code block out of the question that status shows | #1229 |
| Two cases #1236's criteria don't test: a reply hook that was removed later, and the same race in `record_question` | none; #1236 needs the criteria |
| An open question holds work that doesn't depend on the answer | none; the maintainer hasn't decided whether to file it |
| Escaped backticks can hide a question from the backup check, and a reference link's question mark can count as one | none; left on purpose, since `wfctl ask` is the main path |

## What the measurement doesn't cover

Missing:

- Work after the measurement's cutoff at 2026-12-15T21:36:06Z, including this record.
- The live Sonnet sessions used as walkthroughs. No Sonnet call appears in the measurement, so their tokens and time aren't in the totals.
- The testing review as its own run. Only the code, security, and plan reviews are listed.
- Output tokens for each review run, elapsed time for the 3 plan reviews, and whether findings in code and security runs 3 and 4 came from earlier fixes.
- The maintainer's active effort. Waiting time is an upper bound that includes reading.
- CodeRabbit's cost.
- Automatic compaction with a question open, which was never run. A typed `/compact` was.
- The combined tests for this branch and PR #1225 weren't run in this session.

Inferred:

- Every stage figure. No call is linked to its stage by a record, and 8% of output tokens have no stage, mostly work after the last review.
- Agent time, agent effort, and the link between token use and this branch.

The `session_end` figure is 2026-12-15T18:40:53Z, the last time a session was wrapped up. Calls are counted until 21:35:56Z, so the totals do include the full verify, the sign-off, and the PR.
