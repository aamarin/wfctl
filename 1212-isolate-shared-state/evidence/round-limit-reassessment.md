# Reassessing the round limit in a shared folder

Security round 3 (run 003, head c15beeea) found two more defects in how a shared
`WFCTL_STATE_DIR` handles the round limit. `review/limit-message` has already been
corrected twice (b82bdbef and e53f9009), so this is a reassessment and no fix.

## Intended outcome

`wfctl review start` and `wfctl status` report the same count (FR-015). An issue's
branches share one count, and it stops at the limit (FR-013 and E3 in
`state-folder-per-branch`). The user can tell when another branch ran some of the
rounds, so they know to read its findings before they sign off.

## What fails

Both were reproduced on 2026-12-16 at c15beeea.

1. One branch ran 1 round and the other ran 3, and the limit was then lowered to
   3. `review start` said 4 rounds had run and this branch had a record of 3.
   `wfctl status` said "has used its 3 review rounds, and this branch has a record
   of 3 of them", which hides the other branch's round.
2. With 3 of 4 rounds used, both branches started a review at the same moment.
   Both got round 4 of 4, so 5 rounds ran. In the default layout, the second start
   waits for the first.

## Why cases keep turning up

In a shared folder, `issue_of` returns None, because no delivery record is kept
there. Two other things depend on the issue, and they go missing with it: the lock
that makes two branches take turns, and `CapPlace`, the one description of the
limit that both commands print. Each earlier fix rebuilt part of that description
in one command. Both assumed the count can't pass the limit, and the first
reproduction shows it can.

## Options

1. Keep the accepted design, and stop tying the lock and the description to the
   delivery record. `review start` locks the folder that holds the issue's rounds
   in every layout. Both commands print the limit in a shared folder from one value
   that holds the rounds used, the limit, and this branch's number.
2. Keep delivery records in a shared folder, so it works as the default layout does.
   This removes the special case, but it changes `state-folder-per-branch` and
   threat E7 in `delivery-rounds-limit-agent-sign-off`, which both need new
   acceptance.
3. Leave both defects and document them.

Option 1 is recommended. It closes the class, since no second copy of the text or
the lock is left to fall behind, and it changes no accepted record.

## Tests it needs

1. Status and `review start` give the same numbers below, at, and past the limit,
   for one group and for two.
2. Two branches that start the last round together get one round between them.
3. The default layout's output and locking don't change.

## Result

The maintainer approved option 1 on 2026-12-16. It's in 3e5861d7 (tests) and
d0156f35 (fix), and no architecture record changed.

We ran c15beeea and the new code with real processes in separate worktrees. To make
starts overlap every time, both versions waited 1.5 seconds between reading the
count and recording the round. Without that wait, neither version failed in 20
trials, so the defect is rare in normal use.

| Check | Before | After |
| --- | --- | --- |
| 2 branches start round 4 of 4 together, shared folder | 5 or more rounds in 10 of 10 trials | 4 rounds in 10 of 10 |
| 6 branches start it together, shared folder | 5 or more rounds in 10 of 10 trials | 4 rounds in 10 of 10 |
| The same two checks in the default layout | 4 rounds in 20 of 20 | 4 rounds in 20 of 20 |
| The limit lowered to 3 after 4 rounds | status said 3 rounds, `review start` said 4 | both say 4 |
| Rounds run by 11-a, 11-b, 11-b, 11-a | saved as 1 and 4, and 2 and 3 | the same |

After a rename, both commands say the branch has a record of 0 rounds, since its
earlier runs stay in the folder under its old name. The count still holds, so the
rename gives back no round. This is how it worked before the change too.

The fix still needs a security review, which is the maintainer's decision.
