# The round limit after a mid-issue upgrade (#1242)

Run on 2026-12-16 at `e074995f`. Two branches on one issue, `637-second` and `637-x`,
each had 2 reviews per group from an older wfctl. The last code review on `637-x`
found a blocker. `637-second` was then merged with `637-x`. The limit is 4 rounds.

## What each branch's records show

| Setup | `637-second` | `637-x` | Top of the shared folder |
| --- | --- | --- | --- |
| Default | runs 1 and 2, then 2 new ones | runs 1 and 2 | doesn't apply |
| `WFCTL_STATE_DIR` set | none | none | runs 1 to 4, with no branch named |

## Whether the agent is refused

The agent's sign-off on `637-second` is refused in both setups. `wfctl status` and
`wfctl review start` don't offer it either.

1. **Default:** 2 of the 4 rounds don't record which branch ran them.
2. **Shared folder:** the 4 rounds are from an older wfctl and name no branch.

## What the count holds

Both setups count 4 of 4 rounds. In the default setup, those are the 4 reviews on
`637-second`, so the count leaves out the 2 on `637-x`. In the shared folder, the
count includes all 4 old reviews.

After a person signs off, the count restarts at 0 of 4. Once `637-second` has run 4
clean rounds of its own, the agent can sign off. This means the person's sign-off
also accepts the blocker found on `637-x`.

## What the person is told

1. **Default:** the message says "at most 4 of them ran on this branch, since 2 don't
   record which branch ran them". It doesn't name `637-x` or say that it was
   reviewed, which is the gap #1242 describes.
2. **Shared folder:** the message says 4 rounds are from an older wfctl and name no
   branch, and it gives the folder that holds them. It doesn't mention the blocker.

Until #1242 is fixed, a person has to read every branch's latest reports before
signing off in this case. `docs/reference.md` says how.

`test_the_agent_stops_when_both_branches_have_older_reviews` keeps the default case.
It checks the refusal and the count, and not the part of the message #1242 will
change.
