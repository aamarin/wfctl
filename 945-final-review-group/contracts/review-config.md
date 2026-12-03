# Contract: the `when` key, the refusal, and the run order

## `wfctl.json`

```json
{
  "review": {
    "commands": { "coderabbit": "coderabbit-review" },
    "groups": [
      { "group": "rabbit", "when": "first",
        "reviewers": [ { "name": "coderabbit", "count": 1 } ] }
    ]
  }
}
```

`when` is optional. Its only value is `"first"`, and at most one group carries it. `security` and `code` can't carry it. Only the trunk's copy counts.

## `wfctl review groups`

The first group is listed first:

```text
rabbit    code-review         r1 coderabbit
security  reviewing-security  s1 s2 s3 claude
code      code-review         c1 c2 c3 claude
```

## `wfctl review start <other group>` before the first group has reviewed

Exit 1, no run record written:

```text
✗ rabbit runs first, and it hasn't reviewed this branch yet
  Run wfctl review start rabbit, commit fixes for what it finds, then start security.
  If rabbit can't run, ask the user to sign off on rabbit alone: wfctl review sign-off --group rabbit --head <sha>
```

The refusal lifts exactly when `unreviewed` stops listing `rabbit`, the same check the guard runs.

## `wfctl review sign-off --group <name>`

`--group` takes `--head` like the ordinary form. Under Claude Code `--head` is required, and the command refuses when the branch is at any other commit, before it writes anything.

For the trunk's first group, it shows the commit and asks to confirm, as an ordinary sign-off does, then records a sign-off that covers only that group:

```text
✓ signed off rabbit at 3f2a1c9; security and code still review every commit
```

When the first group already owes nothing, it writes nothing:

```text
rabbit has nothing unreviewed; no sign-off needed
```

The one exception is a failed note write. If `reviews/first-sign-off.json` is at the head and the note isn't, it writes the note again, as the ordinary form does for its own sign-off:

```text
✓ recorded the rabbit sign-off through 3f2a1c9 as a review note
```

For any other group, exit 1, nothing written:

```text
✗ only the first group can be signed off alone, and that's rabbit
  To sign off every group, run wfctl review sign-off without --group.
```

With no first group on the trunk, exit 1, nothing written:

```text
✗ this repository has no first review group, so --group has nothing to sign off
```

## `wfctl check config`

```text
review group 'rabbit': when must be "first"
review groups 'rabbit' and 'extra' are both first; only one group can run first
review group 'security': security and code can't be first
```
