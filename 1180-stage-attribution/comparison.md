# Stage figures under classify 2 and classify 3

This compares the stage figures of three delivered branches under the old rules (`classify 2`, read from each branch's stored `measurement.json`) and the new ones (`classify 3`, rebuilt from the same `measurement-records.jsonl` with this branch's code). It shows what the new rules move and what they still can't decide. It claims no savings: a figure that moves from review to unattributed is a label that was wrong, not work that went away.

## What changed

Under `classify 2`, every call after a branch's first review was review or correction. Under `classify 3`, a call is review only when a record or a rule ties it to a review, and it's unattributed with a reason when nothing does. Calls and output tokens are delivery only, so measuring calls are left out of both columns.

| Branch | Stage | classify 2 calls | classify 2 output | classify 3 calls | classify 3 output |
| --- | --- | ---: | ---: | ---: | ---: |
| 1078 | review | 407 | 194,525 | 321 | 177,324 |
| 1078 | correction | 22 | 19,904 | 47 | 20,185 |
| 1078 | implementation | 70 | 35,077 | 68 | 34,880 |
| 1078 | unattributed | 2 | 175 | 65 | 17,292 |
| 354 | review | 399 | 216,898 | 306 | 196,897 |
| 354 | correction | 31 | 23,941 | 90 | 36,391 |
| 354 | implementation | 8 | 4,596 | 8 | 4,596 |
| 354 | unattributed | 2 | 140 | 36 | 7,691 |
| 1167 | review | 2,661 | 1,624,371 | 1,901 | 1,314,172 |
| 1167 | correction | 286 | 283,184 | 234 | 128,288 |
| 1167 | implementation | 76 | 54,940 | 73 | 54,310 |
| 1167 | unattributed | 2 | 139 | 817 | 465,864 |

Planning and verification don't change on any branch, since both rules read the same evidence as before.

On 1167, review falls from 77% of calls to 55%, and 465,095 output tokens leave the review and correction rows. Of those tokens, 258,263 read `no-evidence-after-review` and 206,832 read `run-never-completed`. Correction falls on 1167 too, because `classify 2` counted every subagent after the first review as correction, and most of those subagents now take their coordinator's label.

## How each stage was attributed

Each stage row now says how many of its tokens a record named and how many a rule inferred:

| Branch | Recorded | Inferred | Unattributed |
| --- | ---: | ---: | ---: |
| 1078 | 157,172 (46%) | 169,880 (49%) | 17,292 (5%) |
| 354 | 179,801 (52%) | 159,507 (46%) | 7,691 (2%) |
| 1167 | 1,091,003 (47%) | 752,158 (33%) | 465,864 (20%) |

Every recorded token is review: a reviewer linked to a report slot, or the writer of a plan or testing review pass. Every other stage is inferred.

## The coordinator work the issue asked about (SC-001)

The issue counted the coordinator calls after the first review that wrote nothing, committed nothing, and ran no verification. `classify 2` put all of them under review. Under `classify 3`, they split as follows:

| Branch | Total output | Review | Correction | Unattributed |
| --- | ---: | ---: | ---: | ---: |
| 1078 | 36,985 | 14,163 | 11,796 | 11,026 (`no-evidence-after-review`) |
| 354 | 44,145 | 15,799 | 21,026 | 7,320 (`no-evidence-after-review`) |
| 1167 | 388,544 | 62,065 | 76,941 | 249,538 (158,617 `no-evidence-after-review`, 90,921 `run-never-completed`) |

The 1167 total is 388,544 rather than the 382,442 the issue gives. The issue's figure was taken under the old measuring rule, which counted the whole turn of a checkpoint as measuring. This branch counts only the measuring call, so a few calls return to delivery.

## The rows reconcile (SC-003)

On all three branches, the activity rows and the position rows each add up to the delivery's calls and output tokens: 668 calls and 344,344 tokens on 1078, 591 and 346,999 on 354, and 3,437 and 2,309,025 on 1167.

## Limits

1. The stored records have no `Corrects` field, since they were collected before this change. Rule 5, fix commit, never fires on them. Re-reading the commits from git found none, because the three branches' refs are gone after their merge, so correction here comes from the review windows alone.
2. Fifteen of 1167's 28 review runs never recorded a completion, and the calls in their windows read `run-never-completed`. That share falls once runs record their completion, and these rules don't guess it.
3. On 1167, 1,145 calls sit at position `complete`. They follow `resume` events for `complete` logged during the fix loop, so position alone doesn't place them, which is why position and activity are reported apart.
4. Rule 8, task counts, waits on the maintainer (`step-events-carry-task-counts`), so a return to new work after a review reads as `no-evidence-after-review` rather than implementation.
5. The figures come from three branches of one repository, collected by one agent.

## Where this leaves the figures

Most review tokens are now recorded against a named report or pass, and what's left over is reported as unattributed with a reason, not folded into review. The largest remaining gap is the 1167 runs with no recorded completion, and it closes as the review records do.
