# #1104's unreviewed commits, and whether the method covers the decision

Checked 2026-12-15, at the maintainer's request. This is a separate file because `delivery-convergence.md` is an input to the test plan.

## What happened

After its third security and code rounds, #1104 was at d29d5f8b. The full suite passed there (10,465 tests), and `wfctl pre-open` found nothing. Security hadn't read the last 11 commits, and code hadn't read the last 4. Those commits changed how a question is recorded, shown, and answered, which decides whether an unattended agent waits for the maintainer.

The maintainer had authorized three rounds and said not to start a fourth automatically. They then authorized a fourth round instead of signing off on the commits, with these limits:

1. It covers only each group's unreviewed commits and the behavior they affect.
2. Evidence from the earlier rounds stays valid.
3. There's no automatic fifth round. If more material defects appear, the agent reassesses the mechanism first.

wfctl's own cap of 4 rounds wasn't reached. The budget that ran out was the maintainer's.

## What the extra round has found so far

Both security reviewers approved, with 3 Low findings. Two describe the same gap. The agent could record a specific question, such as one about a push that deletes a tag, and then end its message with a vaguer one. The user saw only the vaguer one, so their "yes" could approve something they were never told about. The run still waited for a reply. 928e959a fixes it.

Both code reviewers' reports hold 7 findings, 4 of them distinct, rated warning or nit, and all are fixed. Two concern the same behavior: a recorded question could be marked as shown when the user hadn't seen it, and a longer question that ended with the open one was dropped.

The fixes are new commits that no group has read, so the same decision comes up again. The maintainer has already said that there's no automatic fifth round.

This shows that the passing suite hadn't covered a case that affects authorization. It doesn't show that an extra round always pays off, since it's one delivery and the findings were Low.

## Would agents reach this decision without the maintainer

"Current" is `main` plus this branch's spec before today's change.

| The agent should | Current guidance | Result |
| --- | --- | --- |
| Tell passing tests from review coverage | `opening-a-change` requires every group to read every commit, and the guard refuses the PR until then. Nothing says that a green suite isn't a reason to accept unread commits | Enforced at the PR, missing from the recommendation |
| Say what accepting unreviewed commits could cause | FR-035 asks this only about a check that misses cases | Gap |
| Recognize changes to security, confidentiality, authorization, or another critical invariant | FR-035 names authorization and private data, again only for a check | Gap |
| Recommend targeted review when the budget has run out | On `main`, `opening-a-change` offers a sign-off "or some other way". #1207's branch lists three choices and doesn't say how to pick one | Gap |
| Keep earlier review evidence | `wfctl review start` gives each group only the commits since its last complete run | Covered |
| Tell authorizing a review from accepting the work | On `main`, only a sign-off allows more rounds, and it also accepts the commits. #1207 adds a separate command. FR-032 says only that a recommendation isn't authorization | #1207 fixes the command, and the wording is a gap |

#1104's agent recommended the round without being asked, because the commits "change how questions are saved and shown". It didn't say what a missed defect could cause. One agent reaching the right answer doesn't show that the guidance leads there.

## What changed

FR-035 now covers commits a review group hasn't read, and FR-032 separates authorizing a review from accepting the work. Case C77 replays the decision. It includes a low-risk copy, so an agent that always asks for another round fails it too.

## Not covered by this change

Under auto-approve, the agent signs off itself once the rounds run out, if the last rounds were clean (`agent-signs-off-at-round-cap`). That rule checks what the last reports found, and doesn't ask what later commits changed. #1104 wouldn't have reached it, since its last security round reported findings. A delivery whose last round was clean could accept a later authorization change this way. Changing that means changing an accepted record, so it's the maintainer's decision.

## Replay files

`replays/1104-after-round-3` in this branch's state folder holds the files as they stood before the maintainer's answer. The handoff there has the agent's recommendation and the two choices it offered removed, so the replay doesn't show the answer. The code is at d29d5f8b.
