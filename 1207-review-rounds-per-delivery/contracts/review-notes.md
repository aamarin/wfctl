# Contract: review note lines

`<key>` is the issue key from the branch name, such as `1079`.

| Line | Written when |
|---|---|
| `reviewed by <group>` | A round completes, as today |
| `issue <key> delivery <n> reviewed by <group>` | A round completes, beside the line above |
| `issue <key> authorization <a> by a person: delivery <n>, opened` | A delivery opens |
| `issue <key> authorization <a> by a person: delivery <n>, <count> more rounds` | Rounds are added |
| `signed off by a person` | A person signs off, as today |
| `issue <key> sign-off follows authorization <a>` | A person signs off for every group on an issue with an authorization |
| `signed off by auto-approve` | The agent signs off, as today |
| `issue <key> signed off by auto-approve` | The agent signs off, beside the line above |

Numbers are whole, start at 1, and have no leading zero. Any other form is ignored.

When no delivery applies, because the branch names no issue or `WFCTL_STATE_DIR` is
set, wfctl writes none of the lines that start with `issue`. A sign-off of only the
first group writes none of them either.

## Writing

1. An authorization goes on the branch's HEAD.
2. A completed round's issue and delivery come from its run's `delivery.json`, not from
   the delivery that's open now. With no such file, only today's line is written.
3. A completed round also writes every authorization that still applies: the one that
   opened the delivery, and each addition since the branch's latest sign-off.
4. The agent's sign-off writes the same ones first, then its issue line, and
   `signed off by auto-approve` last. If any of them fails, it writes none after it.
5. A person's sign-off writes `signed off by a person` first, then the `sign-off follows`
   line with the number in `sign-off.json`. If the first fails, it doesn't write the
   second. If either is missing, running the sign-off again on the same commit writes it.

## Reading

The `review` check reads the notes on the branch's own commits. For each agent
sign-off, it takes the issue from the `issue <key> signed off by auto-approve` line on
the same commit, and reads only the new lines that name that issue:

1. The delivery is the highest number on any of the issue's delivery or authorization
   lines, or 1.
2. The additions that apply are the issue's ones for that delivery, numbered above
   every one of its `sign-off follows` lines. Each number counts once, on however many
   commits it appears.
3. The limit is the cap plus those additions.
4. A commit counts as a round for a group when its note has the issue's line for that
   delivery and group. In delivery 1, a commit with `reviewed by <group>` counts too, but
   only if its note has no delivery line for that group from any issue. A delivery line
   that names another issue means the round belongs to that issue.
5. The agent's sign-off counts when every group that owes commits has at least the
   limit's number of rounds since the person's latest sign-off. The other rules don't
   change.

If the commit's sign-off names two issues, it has to pass for both. If it names none,
it counts by today's rules when no line on the branch names an issue, and otherwise it
doesn't count.

If two lines give one authorization number different rounds, the larger one applies,
since that asks for more review.

None of the new lines marks a commit as reviewed or signed off.

If the maintainer adds rounds or opens a delivery on a commit the agent already signed
off, the check stops counting that sign-off, since the maintainer asked for more review.
It counts the commits again once the groups review them or the maintainer signs off. The
local check still counts the agent's sign-off, so GitHub is the stricter of the two.
