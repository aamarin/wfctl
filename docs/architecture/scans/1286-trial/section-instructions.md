# How to write "Where this stands"

Write this section at the top of the issue's body after a PR that doesn't finish
the issue merges. Replace it after each later merge. The PR bodies keep what was
true at each merge, so don't repeat their detail.

## Where this stands

As of PR #<number>, merged <date>.

**Merged:** each PR, with what a user has now in a few words.

**Met:** the criteria with evidence, by number, and the PR that has the evidence.
Count the criteria in the issue as it is now. Say whether the goal itself is shown.

**Accepted as is:** each limitation the maintainer accepted, with the date and
where they said it. Leave out a problem that's only listed as open.

**Still owed:** one row for each thing, including a follow-up that only a comment
or a PR body mentions.

| What's owed | State | Carried by | Next step, and who has to approve it |
| --- | --- | --- | --- |

- State is one of: not built, built but not verified, failed, unknown.
- Carried by is an open issue that covers it, "this issue", or "nobody".
- Put a deployment, a live check, or another production action in its own row.
  If no record says whether the work is released, say "unknown".

Every criterion appears once, under Met, Accepted as is, or Still owed. Use only
the records. If they disagree, use the newest and say so. Link another issue
without copying its state, since that changes.
