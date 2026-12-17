# Data model: Keep review commits when a worktree is removed

## Files

In the branch's state folder, which can sync:

| Path | Holds | Mode |
| --- | --- | --- |
| `kept-review-heads.json` | The list of heads | 0600 |

In the branch's private folder, `$XDG_STATE_HOME/wfctl-private/<project>/<branch>/`, which never syncs a bundle:

| Path | Holds | Mode |
| --- | --- | --- |
| `kept-review-heads/` | The bundle | 0700 |
| `kept-review-heads/heads.bundle` | One ref for each kept head, `refs/kept-review-heads/<sha>` | 0600 |
| `kept-review-heads/heads.lock` | Nothing. A removal locks it while it replaces the bundle | 0600 |

The shared writer function creates the private folder and writes one ignore file at its top, `wfctl-private/.gitignore`. Two checkouts whose main folders have the same name share the private folder, so one bundle can hold heads from both.

## The list

```json
{
  "version": 1,
  "bundle": "kept-review-heads/heads.bundle",
  "needs": ["406ccb22…"],
  "heads": [
    {"sha": "0f30e3ab…", "state": "kept"},
    {"sha": "354d668a…", "state": "missing"},
    {"sha": "1e3be1bb…", "state": "not-kept", "reason": "incomplete"},
    {"sha": "d17052f3…", "state": "on-main"}
  ],
  "unreadable_records": 0
}
```

1. `bundle` is the path from the branch's private folder, never the full path on the machine. It's `null`, `needs` is empty, when the branch has no bundle wfctl could read.
2. `heads` is sorted by SHA and has each head once. It includes every head the run records name, and every head the old bundle held.
3. `reason` is present only on `not-kept`.
4. `kept_earlier` is `true` on a `not-kept` head that an earlier removal kept. The list replaces the one that said `kept`, so without it the next removal would call the commit missing.
5. Nothing in the file names a review group, a run, or text from Git.

## States

| State | When |
| --- | --- |
| `on-main` | `main` on the remote has the commit |
| `kept` | A bundle wfctl could read holds it after the removal |
| `missing` | Neither the clone nor a readable bundle has it, the old bundle wasn't unreadable, and the list already on disk doesn't give it as `kept`, `bundle-elsewhere`, or `kept_earlier` |
| `not-kept` | Anything else, with a reason |

wfctl decides them in that order. When `main` can't be found, no head is `on-main`.

## Reasons

| Code | Printed as |
| --- | --- |
| `no-remote-main` | can't find main on the remote |
| `inside-state-repo` | the private folder is inside the state repository |
| `outside-private-folder` | a link leads out of the private folder |
| `gitignore-in-use` | the private folder has a .gitignore wfctl didn't write |
| `not-ignored` | a Git repository above the private folder doesn't ignore it |
| `old-bundle-unreadable` | can't read the earlier bundle |
| `incomplete` | some of the commit's files are gone |
| `cannot-write` | can't write to the private folder |
| `timed-out` | Git took too long |
| `git-failed` | Git couldn't build the bundle |
| `bundle-elsewhere` | an earlier removal kept them in another bundle |
| `bundle-in-use` | another removal is using the bundle |

If the old bundle is unreadable, every head that isn't on `main` is `not-kept` with that code, since the bundle may hold it and wfctl leaves that file alone.

## What wfctl does with the bundle

| Old bundle | New heads to keep | Result |
| --- | --- | --- |
| none | none | no bundle |
| none | some | write one |
| readable | none | leave it as it is |
| readable | some | write one with both, leaving out heads now on `main`, then replace it |
| unreadable | any | leave it as it is |
