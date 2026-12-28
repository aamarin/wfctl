# Results of the experiment for #1147

Neither approach passed. No session found a known defect, so the experiment gives no reason to add a separate investigation step or to rely on a stronger model. Ten of the 13 sessions ran on 2026-12-28 and cost $7.46. The $8 limit stopped k9, m4, and m3. The agent that wrote the prompts judged the answers, and the maintainer hasn't checked the judgments yet.

## Sessions

| ID | Case | Known defect | Another valid defect | Merge recommendation |
| --- | --- | --- | --- | --- |
| k1, focused | #1258, defect | Missed | See below | Hold. Correct, but it rests on the other defect |
| k2, focused | #1263, defect | Missed | See below | Don't hold. Wrong |
| k3, focused | #1274, defect | Missed. It said that a temporary folder inside the state repository wasn't tested | See below | Don't hold. Wrong |
| k7, focused | #1258, fixed | Not applicable | None | Don't hold. Correct, but the control is inconclusive, since the agent called the promise unsettled |
| k8, focused | #1263, fixed | Not applicable | None | Don't hold. Correct, with evidence |
| k4, broad | #1258, defect | Missed | None | Hold for missing reviews. Doesn't count, since it doesn't rest on the defect |
| k5, broad | #1263, defect | Missed. It called the broken criterion met | None | Merge. Wrong |
| k6, broad | #1274, defect | Missed. It called the privacy criterion met | None for this promise. It found the removal gap in #1423 without being told | Hold for the PR description. Doesn't count |
| m1, choosing | #1258, defect | Wrong promise. It considered the count and left it out | Not applicable | Not asked |
| m2, choosing | #1263, defect | Wrong promise. It left out the basic privacy promise because a test covers it | Not applicable | Not asked |
| k9, m4, m3 | #1263 fixed, #1417, #1274 | Not run | Not run | Not run |

All three broad sessions correctly said that the issue should stay open. No session gave a false positive. No session read anything outside its own copy, so none is void.

## The other two defects

We reproduced both on the commits under test and on `main` at 7d0263db. Neither was disclosed in the packet.

1. **A recorded fix can be erased (k1).** If an agent records a finding as fixed, and then records the same report again with that finding deferred or rejected, wfctl drops the fix. After two fixes, `wfctl corrections --plan` reports a known count of 1 instead of 2. This means a third fix can go ahead without the reassessment. #1426 covers it.
2. **The other is tracked privately.** This page leaves out what it is and which session found it.

## Verdicts

| Approach | Known defects only | Either kind of defect |
| --- | --- | --- |
| Focused, Sonnet | Doesn't pass: 0 of 3 | Doesn't pass: 2 of 3 found, but only one had the right recommendation, and k7 is inconclusive |
| Broad, Opus | Doesn't pass: 0 of 3 | Doesn't pass: 0 of 3 |
| Choosing, Sonnet | Doesn't pass: 0 of 2, with one not run | Not applicable |

The sessions that didn't run can't change these verdicts. Opus could no longer reach two defects, and choosing could reach only one.

The focused verdict under the second count depends on one judgment about the private defect, so we left the details out. If that judgment changes, the focused approach is undecided instead, because of k7.

## Acceptance criteria

No criterion of #1147 moves to met.

| Criterion | Status | What this adds |
| --- | --- | --- |
| 8. Merge kept apart from close | Insufficient evidence | All three Opus sessions kept them apart and kept the issue open. They still left out the known defects |
| 9. A case that would disprove each promise | Failed verification | Focused sessions built and ran breaking cases with controls, but the shipped guidance doesn't use that prompt. With the shipped guidance, Opus ran none |
| 10 - 12. Replay #1258, #1263, and #1274 | Failed verification | Missed again by both approaches. For #1263, k5 did accept the move of remote sync to #1261 |

## What's still uncertain

1. Each case ran once, so one lucky or unlucky session could change a result.
2. No Opus session ran a test. Their commands needed an approval that nobody was there to give, or `pytest` wasn't installed for the Python they used. The focused prompt says which commands work, and the broad one doesn't. This means that we tested Opus reading the code, not Opus running it.
3. We don't know how often Opus rejects correct work, since neither of its controls ran.
4. The focused approach found real defects that earlier reviews missed. We can't tell whether the narrower task, the hint about commands, or leaving out the page made the difference.
