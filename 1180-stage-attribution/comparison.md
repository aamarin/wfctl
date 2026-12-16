# Stage figures under classify 2 and classify 3

This compares the stage figures of three delivered branches under the old rules (`classify 2`, read from each branch's stored `measurement.json`) and the new ones (`classify 3`, rebuilt from the same `measurement-records.jsonl`). The `classify 3` figures were recomputed after the merge of `main` and the last rule change (`aa2ab646`). It shows what the new rules move and what they still can't decide. It claims no savings: a figure that moves from review to unattributed is a label that was wrong, not work that went away.

## What changed

Under `classify 2`, every call after a branch's first review was review or correction. Under `classify 3`, a call is review only when a record or a rule ties it to a review, and it's unattributed with a reason when nothing does. Calls and output tokens are delivery only, so measuring calls are left out of both columns.

| Branch | Stage | classify 2 calls | classify 2 output | classify 3 calls | classify 3 output |
| --- | --- | ---: | ---: | ---: | ---: |
| 1078 | review | 407 | 194,525 | 321 | 177,324 |
| 1078 | correction | 22 | 19,904 | 62 | 27,780 |
| 1078 | implementation | 70 | 35,077 | 68 | 34,880 |
| 1078 | unattributed | 2 | 175 | 69 | 19,445 |
| 354 | review | 399 | 216,898 | 306 | 196,897 |
| 354 | correction | 31 | 23,941 | 102 | 47,638 |
| 354 | implementation | 8 | 4,596 | 8 | 4,596 |
| 354 | unattributed | 2 | 140 | 45 | 12,344 |
| 1167 | review | 2,661 | 1,624,371 | 1,901 | 1,314,172 |
| 1167 | correction | 286 | 283,184 | 254 | 155,332 |
| 1167 | implementation | 76 | 54,940 | 73 | 54,310 |
| 1167 | unattributed | 2 | 139 | 828 | 474,399 |

On 1167, review falls from 77% of calls to 55%. The unattributed output there is 258,263 `no-evidence-after-review`, 206,832 `run-never-completed`, 8,535 `pass-findings-not-recorded`, 630 `no-activity-evidence`, and 139 `no-step-event`.

## How each stage was attributed

| Branch | Recorded | Inferred | Unattributed |
| --- | ---: | ---: | ---: |
| 1078 | 157,172 (46%) | 167,727 (49%) | 19,445 (6%) |
| 354 | 179,801 (52%) | 154,854 (45%) | 12,344 (4%) |
| 1167 | 1,091,003 (47%) | 743,623 (32%) | 474,399 (21%) |

## The coordinator work the issue asked about (SC-001)

The issue counted the coordinator calls after the first review that wrote nothing, committed nothing, and ran no verification. `classify 2` put all of them under review. Under `classify 3`, they split as follows:

| Branch | Total output | Review | Correction | Unattributed |
| --- | ---: | ---: | ---: | ---: |
| 1078 | 36,848 | 14,026 | 11,796 | 11,026 (`no-evidence-after-review`) |
| 354 | 44,145 | 15,799 | 21,026 | 7,320 (`no-evidence-after-review`) |
| 1167 | 388,220 | 61,741 | 76,941 | 249,538 (158,617 `no-evidence-after-review`, 90,921 `run-never-completed`) |

The 1167 total is 388,220 rather than the 382,442 the issue gives. The issue's figure was taken under the old measuring rule, which counted the whole turn of a checkpoint as measuring. This branch counts only the measuring call, so a few calls return to delivery.

## The rows reconcile (SC-003)

On all three branches, the activity rows and the position rows each add up to the delivery's calls and output tokens: 668 calls and 344,344 tokens on 1078, 591 and 346,999 on 354, and 3,437 and 2,309,025 on 1167.

## Limits

1. The stored records have no `Corrects` field, since they were collected before this change. Rule 5, fix commit, never fires on them, and the three branches' refs are gone, so correction here comes from the review windows alone.
2. The stored records have no task counts, so rule 8 never fires and no call reads `conflicting-evidence`. A return to new work after a review can't be told apart on these branches.
3. 340 calls on 1167 sit in the windows of review runs that never recorded a completion.
4. On 1167, 1,145 calls sit at position `complete`. They follow `resume` events for `complete` logged during the fix loop, so position alone doesn't place them.
5. The figures come from three branches of one repository, collected by one agent.
