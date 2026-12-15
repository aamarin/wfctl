# What the removal hook prints

The lines appear after `✓ saved …` and before the state store's line. The exit code never depends on them.

| Outcome | Lines |
| --- | --- |
| Heads newly kept, or kept in an earlier bundle | `✓ kept 8 discarded review commits in <path>` and `  This file stays on this machine. It can hold discarded code or credentials, so don't share it.` |
| Heads missing | `⚠ 2 review commits were already missing: 354d668, 1e3be1b` |
| Heads not kept | One line for each reason: `⚠ couldn't keep 3 review commits (can't find main on the remote)` and `  The removal goes ahead. Git deletes them from this clone after about two weeks.` |
| Heads an earlier removal kept in a bundle this branch doesn't have here | `⚠ couldn't keep 2 review commits (an earlier removal kept them in another bundle)` and `  The removal goes ahead.` |
| Run records that can't be read | `⚠ couldn't read 1 review record, so its commit isn't listed` |
| The list can't be written | `⚠ couldn't write <path>, so nothing records what was kept` |
| An unexpected error | `⚠ couldn't keep the review commits (<error>)` |
| Every head is on `main`, or no review ran | nothing |

1. One commit reads `1 discarded review commit`, and `it` in place of `them`.
2. A path is printed as it is, with no markup read from it. The bundle's path is the full path in the private folder, since the line goes only to the user's terminal.
3. More than 10 missing SHAs print the first 10 and `and N more`.

## Restoring

`<path>` is the bundle's folder, which the `✓ kept` line prints.

```bash
git fetch <path>/heads.bundle 'refs/kept-review-heads/*:refs/kept-review-heads/*'
git switch --detach <sha>
```

If the clone lacks a commit the list names under `needs`, Git exits 1 with `error: Repository lacks these prerequisite commits:` and names it.
