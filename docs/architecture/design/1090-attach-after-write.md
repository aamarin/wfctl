---
status: proposed
governs: trackers
---

# wfctl attaches a drawing in its own call after the write

## Context

`wfctl issue create` and `edit` need to carry a drawing, and so does a PR once the agent opens it. The tracker config gains an `attach` verb (`backend-tracker-attaches-drawings.md`), and this record decides how `create` and `edit` use it.

The GitHub CLI can upload during the write itself, since `gh issue create --attach` files the issue and uploads in one command. A PR can't work that way through wfctl, because the agent opens it with `gh pr create`, and the worktree guard lets only one exact form of that command through. So a PR's drawing has to go on after the PR exists, whatever an issue does.

## Verified

- `gh issue edit <id> --body-file <file> --attach '<file>#<alt>'` and `gh pr edit` take the same option, and both rewrite a body reference to the attached file (`gh help issue edit`, `gh help pr edit`, 2026-12-09).
- If an upload fails, `gh issue create` still files the issue and exits non-zero (`gh help issue create`, 2026-12-09).
- An SVG uploaded with `--attach` renders inline, with its alt text kept (#1113).

## Assumed

- A body reference to `./drawing.svg` that points at nothing renders as a broken image on GitHub, not as text that hides the drawing's absence. A test issue confirms this before the plan relies on it.

## Direct baseline

Pass the file to the `create` and `edit` verbs. The GitHub create script adds `--attach` to `gh issue create`, so the issue is filed with its drawing in one command and never shows a broken reference.

## Decision

`create` and `edit` keep their verbs as they are. When they're given `--attach`, wfctl runs its checks, writes the issue, and then runs the `attach` verb with the new issue's id. `wfctl change attach` runs the same verb for a PR, and the same checks and read-back serve both.

1. A check that fails refuses the command before anything is written.
2. A failed or unconfirmed attach after the write reports the issue's id and the reason code, and the agent runs `wfctl issue attach <id>` again.

## Diagram

```
             baseline                              decision

          ┌──────────────────────┐            ┌──────────────────────┐
          │ create (+ files)     │            │ create     edit      │
          │ edit   (+ files)     │            └──────────┬───────────┘
          │ change: no path      │                       │ then
          └──────────┬───────────┘            ┌──────────▼───────────┐
                     │                        │ attach  (issue, PR)  │
                     │                        └──────────┬───────────┘
═════ the tracker config: one entry per verb, per section ══════════════
                     │                                   │
          ┌──────────▼───────────┐            ┌──────────▼───────────┐
          │ 3 entries each take  │            │ 1 entry per section  │
          │ files; PRs need a 4th│            │ takes files          │
          └──────────────────────┘            └──────────────────────┘
```

The baseline spreads the upload over every write entry, and a PR still needs a fourth path, since wfctl doesn't open PRs. The decision puts the upload in one verb per section, so a backend author implements it once for issues and once for PRs, and an existing `create` or `edit` entry in a custom backend keeps working unchanged. The change this absorbs is a new place a drawing goes, such as a comment, which becomes one more caller of the same verb.

## Considered

- **The baseline, files passed to `create` and `edit`.** The issue never shows a broken reference, even briefly. We didn't choose this because each backend would have to teach three entries to upload, and an older custom `create` entry would drop the files with no error. A PR would still need the separate verb.
- **Upload first, then write the body with the uploaded URL.** The body would be complete in one write. We didn't choose this because GitHub uploads an attachment against an issue or PR that exists, and `gh` offers no upload without one.

## Consequences

- An issue filed with `--attach` exists for a moment with the local reference in its body. If the attach then fails, the issue stays that way until the agent runs the attach again, and wfctl prints the command with the issue's id.
- `attach` relies on `create` printing the new item's reference as its first line, in a form the backend's own `attach` takes as its id. The GitHub script already prints the issue URL there, and the `scaffold-tracker` skill tells a custom backend's author to do the same.
- `create --attach` makes two backend calls instead of one, so it takes longer and logs two actions, `issue-create` and `issue-attach`.

## Verification

- A fake backend with no `attach` verb makes `wfctl issue create --attach` refuse with `unsupported`, and the fake's `create` never runs.
- A fake backend whose `attach` exits 0 without changing the body makes the command report `not-shown` with the issue's id.
- A file that fails a check is refused as `invalid` before any backend call.

## Log

- 2026-12-09  proposed  — #1090 level 3: the maintainer chose one wfctl attach over issues and PRs, which a PR can only take after it's opened
