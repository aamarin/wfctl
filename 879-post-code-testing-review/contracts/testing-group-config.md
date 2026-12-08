# Contract: adding a testing group

A repository turns the post-code testing review on in `wfctl.json` on its
trunk:

```json
{
  "review": {
    "groups": [
      { "group": "testing", "skill": "testing-review",
        "reviewers": [ { "name": "claude", "count": 3 } ] }
    ]
  }
}
```

What follows from it, with no change to wfctl's code:

1. `wfctl check config` reports no problem.
2. `wfctl review groups` lists `security`, `code`, then `testing`, with
   `testing-review` in its second column and ids `t1` to `t3`.
3. `review.rounds` caps the group, and a sign-off resets its window.
4. CI's `review` job and the worktree guard require the group to review every
   commit, from the trunk's list of groups.
5. A repository without the entry keeps `security` and `code` only.

A repository with another group whose name starts with `t` has to name the
testing group differently, since two groups can't share a first letter.

The block above is the one `docs/reference.md` shows, and test C7 parses it
from there.
