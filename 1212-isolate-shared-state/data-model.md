# Data model: Isolate shared state

## Folders

If `WFCTL_STATE_DIR` is set to `<folder>`, its layout matches the default one:

| Path | Holds |
| --- | --- |
| `<folder>/<project>/<branch>/` | One branch's state |
| `<folder>/<project>/.issues/<key>/rounds/<group>/` | One issue's round count |
| `<folder>/` | Old state, which wfctl only reads |

By default, `<folder>` is `$XDG_STATE_HOME/wfctl`, and there's no old state. An
empty variable counts as not set.

## Branch ID

- **Where**: `branch.<name>.wfctl-id` in the repository's local git settings.
- **Value**: a random 32-character hex string (`uuid4().hex`).
- **Created**: the first time the branch gets auto-approve or a sign-off.
- **Renamed branch**: git moves the ID to the new name.
- **Deleted branch**: git deletes it.

## Fields that change

| File or event | Field | Value |
| --- | --- | --- |
| `mode.json` | `branch_id` | Saved when auto-approve is turned on |
| `mode` event | `branch_id` | Saved when auto-approve is turned on |
| `reviews/sign-off.json` | `branch_id` | Left out when no ID could be saved |
| `review-sign-off` event | `branch_id` | Left out when no ID could be saved |
| Status payload | `uncounted_approvals` | A list, empty when every saved approval counts. Each entry has `approval` (`auto-approve` or `sign-off`) and `reason` (`earlier-branch` or `no-branch-id`) |
| `measurement.json` | `uncertain` | `true` if it holds a record from old state that wfctl can't tie to the branch |

#1207 adds its own field to `sign-off.json`, and both fields stay. Turning
auto-approve off saves no ID, so it never fails because of one.

## Rules

1. **An approval counts** only if its saved ID and the branch's ID are both
   non-empty strings and match. A saved ID of any other type, such as `null` or a
   number, is treated as no ID.
2. **A sign-off covers its commits** with or without an ID.
3. **Rounds used** is the largest of the issue's tally, the branch's own runs, and
   the old rounds. Old rounds are the larger of the old tally and the old runs.
4. **Rounds in the window** is rounds used, minus the count the latest sign-off
   saved. If that sign-off has no matching ID, or its count is higher than rounds
   used, nothing is subtracted.
5. **The next run number** is one more than the highest number among the branch's
   runs and the old runs of that group.
6. **The agent's sign-off refuses** if the old rounds in the window are at the cap
   for a group that owes commits.

## States of a saved approval

| Saved approval | Branch's ID | Counts | What wfctl says |
| --- | --- | --- | --- |
| None | Any | No | Nothing |
| ID matches | Same | Yes | Nothing |
| No ID | Any | No | It was saved before wfctl recorded which branch it was for |
| ID differs | Different, or none | No | It belongs to an earlier branch with this name |

A mode file with a `revoked` reason holds no approval. The reason prints as it does
today, even for a reused name, since only approvals are tied to the branch ID.
