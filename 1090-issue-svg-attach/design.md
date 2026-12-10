# An issue or PR filed through wfctl can carry a new SVG drawing

Contexts: trackers, design-method

## Mode

Written under `auto_approve: true`, which the maintainer turned on after the session started. Three decisions the issue kept for the maintainer were put to them in chat and answered before this file was written:

1. Attach the SVG through the tracker, not commit it and link it.
2. One wfctl operation for issues and PRs, run through an `attach` verb each backend maps. The maintainer asked why the verb shouldn't be mapped so wfctl controls it, and agreed once the PR side turned out to work through `gh pr edit --attach`.
3. The PR side ships in this change. Only the line in `opening-a-change` that tells the agent to use it waits for #1109.

The maintainer also approved test issue #1113. The agent answered the remaining gates, with the basis for each, and the maintainer approves them at the PR.

## Problem Statement

An agent filing an issue draws a new SVG in the repository's drawing style, and the drawing shows in the issue body on GitHub. The same operation puts a drawing in a PR body.

Today `wfctl issue create` and `edit` take only a title and a body, and the tracker config has no verb that uploads a file. As a result, the `writing-an-issue` skill sends a new drawing to a Markdown table, mermaid, or ASCII.

## Who this is for, and what success looks like

This is for the agent filing an issue or opening a PR, and the person who reads it on GitHub. Success has four parts:

1. A new SVG shows inline in the issue body, with its alt text, where the skill placed it.
2. A backend that can't attach refuses `wfctl issue create --attach` with a reason code before filing anything.
3. An attach that fails after the issue is filed says so, names the issue, and gives the command that retries it.
4. A PR gets a drawing through `wfctl change attach` the same way.

Basis: the issue's acceptance criteria and the maintainer's three answers.

## Behavior (level 1)

Each state shows what the agent runs and what wfctl prints, judged in that state.

```
1. Backend maps attach, file passes the checks
   $ wfctl issue create --title "…" --body-file body.md \
       --attach drawing.svg --alt "The backend uploads, wfctl checks…"
   https://github.com/aamarin/wfctl/issues/1200
   ✓ drawing.svg shown in #1200                                         true

2. Backend has no attach verb in `verbs`
   ✗ unsupported: this tracker's backend has no `attach` verb — nothing was filed  true

3. File fails a check (missing, not an image, over 10 MB, empty alt, body never references it)
   ✗ invalid: body.md never references ./drawing.svg — nothing was filed          true

4. Issue filed, backend attach exits non-zero
   https://github.com/aamarin/wfctl/issues/1200
   ✗ failed: #1200 was filed without its drawing — run
     wfctl issue attach 1200 drawing.svg --alt "…" --body-file body.md         true

5. Issue filed, attach exits 0, but the body still references the local file
   ✗ not-shown: #1200 still points at ./drawing.svg — run
     wfctl issue attach 1200 … to try again                                   true

6. PR opened by the agent, then
   $ wfctl change attach 1201 drawing.svg --alt "…" --body-file pr-body.md
   ✓ drawing.svg shown in #1201                                         true
```

The sketch above shows each state's meaning. The exact `attach:` and `retry:` lines the commands print are in `contracts/cli.md`, which supersedes this wording.

State 2 says "nothing was filed" because the check runs before `create`. Today a missing write verb prints a notice and exits 0, which would file the issue without its drawing and break success part 2.

States 4 and 5 print the issue's number first, then the reason. An agent reading only the last line still learns that the issue exists, so it retries the attach and doesn't file a second issue.

Each state has a consequence at level 3:

1. State 1 needs the body passed to `attach` as a file, since `gh` rewrites a reference only when the body comes with the upload. wfctl writes it to a temporary file with the reference replaced by the drawing's absolute path (`research.md` R2).
2. States 2 and 3 need the checks to run before `create`, so they live in one function both `create` and `attach` call.
3. State 5 needs a read-back through the `content` verb that matches the local reference and the alt text, without parsing the tracker's own markup.
4. State 6 needs the `changes` section to accept `attach` and the `content` read for a PR.

## Boundaries and Ownership (level 2)

One boundary moves, and it is recorded as accepted by the agent under auto-approve:

- docs/architecture/backend-tracker-attaches-drawings.md — the backend uploads, wfctl checks the file before and the body after and reports a reason code, and the skill draws the SVG and writes its alt text.

The record covers both listed contexts. `trackers` gains the verb in both sections. `design-method` changes the `writing-an-issue` drawing rule.

## Structure (level 3)

| checked | assumed |
|---|---|
| `gh issue edit` and `gh pr edit` take `--attach '<file>#<alt>'` and rewrite a body reference (`gh help`, 2026-12-09) | A dangling `./drawing.svg` reference renders as a broken image, not as hidden text |
| `gh issue create` files the issue even when an upload fails | GitHub keeps the alt text when it rewrites the reference on `edit`, as it did on `create` in #1113 |
| An attached SVG renders inline as `image/svg+xml` (#1113) | GitHub's 10 MB image limit applies to SVG |
| `_substitute` fills a placeholder inside a token, so `{file}#{alt}` works (`wfctl/tracker/_tracker.py`) | |
| `dispatch` returns 0 for a missing verb, so `attach` can't go through it unchanged | |
| `ALLOWED_CHANGES` lists `list`, `view`, `fields`, and `branch` only | |

### Software design decisions

- docs/architecture/design/1090-attach-after-write.md — `create` and `edit` keep their verbs, and wfctl runs `attach` as its own call after the write, the same way for issues and PRs

## Variations considered

- **Commit the SVG and link it.** Set aside by the maintainer, because the link needs a branch nobody deletes and a push per drawing, and a private repository's raw URL needs a token that expires.
- **Separate code for issues and PRs.** Set aside by the maintainer, because both send a file with alt text to a body the tracker owns, and the tracker config already keeps the commands apart by section.
- **Pass the file to `create` and `edit`.** Set aside in the level-3 record, because each backend would teach three entries to upload, and PRs would still need the separate verb.
- **Let the skill run `gh --attach` directly.** Set aside in the level-2 record, because the checks and `gh`'s partial success would live in prose.

## Key Assumptions to Validate

- [ ] A dangling body reference renders as a broken image. Test: edit test issue #1113's body to reference `./missing.svg` and open it.
- [ ] `gh issue edit --body-file --attach` keeps the alt text written in the body. Test: the GitHub backend's integration check during implement, on a test issue.
- [ ] `gh pr edit --attach` renders the same way. Test: on this branch's own PR once it's open, as part of acceptance.

## MVP Scope

In scope:

1. The `attach` verb in both config sections, its placeholders, and `validate_config` support.
2. The GitHub backend's `attach` entries for issues and PRs.
3. `wfctl issue attach`, `wfctl change attach`, and `--attach`/`--alt` on `issue create` and `edit`.
4. The checks before the upload, the read-back after it, and the reason codes.
5. The `issue-attach` and `change-attach` actions in the event log.
6. The `writing-an-issue` drawing rule and the `scaffold-tracker` verb table.

## Not Doing (and Why)

- No line in `opening-a-change` telling the agent to attach to a PR. #1109 rewrites that skill, so the line lands after it as its own change.
- No Jira backend. A repository on Jira maps `attach` in its own backend and gets `unsupported` until it does.
- No change to the drawing style and no renderer, since #1108 researches that.
- No change to how records and views store their SVGs, which is #783.
- No security control. The checks catch files the tracker would reject or show broken, as the level-2 record says.

## Open Questions

None for the maintainer. The plan decides where wfctl writes the temporary body file and how long an upload may take before it reports `timeout`.
