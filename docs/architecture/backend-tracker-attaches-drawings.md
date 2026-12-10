---
status: accepted
diagram: data-flow
governs: trackers, design-method
---

# The tracker backend attaches drawings, and wfctl checks they show

## Decision

The tracker config has an `attach` verb in both its `verbs` section, for issues, and its `changes` section, for PRs. `wfctl issue attach <id> <file> --alt "<text>"` and `wfctl change attach <id> <file> --alt "<text>"` run it, and `wfctl issue create` and `edit` take `--attach <file> --alt "<text>"` and run it after the write. The backend uploads the file through its tracker's own API and replaces the body's reference to the local file with the uploaded one. wfctl checks the file and the body before the upload, reads the body back after it, and reports how the attach ended with a reason code. The `writing-an-issue` skill draws the SVG, writes its alt text, and puts the reference where the drawing belongs in the body.

## Boundary

![The backend uploads the drawing, wfctl checks the file before and the body after, and the skill draws it and writes its alt text.](drawings/backend-tracker-attaches-drawings-data-flow.svg)

The red edge is the claim nobody makes. A backend that exits 0 has run its command, and wfctl reports the drawing as shown only after it reads the body back.

## Context

An issue whose drawing needs a new SVG can't carry it today. `wfctl issue create` and `edit` take a title and a body, and the tracker config has no verb that uploads a file. As a result, the `writing-an-issue` skill falls back to a Markdown table, mermaid, or ASCII for a new drawing. An SVG already committed to the repository can be linked by its commit URL, but that covers only an issue about an existing record.

The GitHub CLI uploads files on four commands: `gh issue create`, `gh issue edit`, `gh pr create`, and `gh pr edit` each take `--attach '<file>#<alt text>'`. When the body references the file, such as `![alt](./drawing.svg)`, `gh` rewrites the reference to the uploaded asset. Test issue #1113 showed that GitHub accepts an SVG this way and renders it inline. The body's reference became a `github.com/user-attachments/assets/` URL, the rendered body shows it as an `<img>` with the alt text kept, and the file is served as `image/svg+xml`. In a private repository, only people with access to the repository can view the upload.

`gh` has one behavior wfctl can't accept. If an upload fails, `gh` still files or updates the issue with the attachments that succeeded and exits non-zero. A skill reading only the exit code can't tell whether the issue exists, and a skill reading only the issue finds it without its drawing.

The maintainer wants the deterministic behavior in code, as for issue search (`backend-tracker-searches-issues.md`), while each repository keeps its own backend. A PR takes a drawing the same way an issue does, so the maintainer asked for one wfctl operation over both, with the differences left to each backend.

## Direct baseline

Add no verb. The skill tells the agent to file with `gh issue create --attach` directly. This needs no code changes. However, it has three problems:

1. The skill names one tracker's command, so a repository on Jira gets instructions it can't follow.
2. Nothing checks the file before the upload, so a missing alt text or an oversized file is found only after the issue is filed.
3. The agent has to read `gh`'s partial success from its exit code and output, so an issue filed without its drawing can pass as complete.

That's why the decision moves the upload behind a backend verb and puts the checks in wfctl.

## Owns truth

The backend uploads the file and rewrites the body's reference. wfctl can't do this, because each tracker uploads through its own API, and wfctl never reads a tracker's vocabulary (`tracker-reads-report-failure.md`).

wfctl decides whether the drawing can be attached and whether it is shown. Before the upload, it checks that the file exists, is an image type the tracker renders, is within the upload limit, has alt text, and is referenced in the body. After the upload, it reads the body back with the `content` verb and checks that the local reference is gone and the alt text is still there. The backend can't report this itself, because a backend that exits 0 can still leave the body pointing at a local path nobody else can open.

wfctl reports the outcome with these codes:

| Code | Meaning |
| --- | --- |
| `shown` | The body no longer references the local file, and the alt text is still there. |
| `invalid` | The file, its alt text, or the body's reference failed a check, and nothing was uploaded. |
| `not-shown` | The backend exited 0, but the body still references the local file or lost the alt text. |
| `unsupported` | The backend has no `attach` verb in the section the command needs. |
| `no-tracker` | The repository has no tracker configured. |
| `bad-config` | The tracker config can't be read, or its `attach` entry is malformed. |
| `failed` | The backend exited non-zero. |
| `timeout` | The backend gave no answer in time. |

Unlike other write verbs, a missing `attach` verb is not a notice with exit 0. `wfctl issue create --attach` checks for the verb and the file before it files anything, so a backend that can't attach refuses the whole command, and no issue is filed without its drawing. A failure after the issue is filed reports the issue's id beside the code, so the agent can run `wfctl issue attach` again instead of filing a second issue.

The skill decides what to draw, writes the alt text, and places the reference. It uses `drawing-style.md` and `choosing-a-drawing.md` for the drawing itself.

## Considered

- **The skill runs the tracker's client directly.** This is the direct baseline. We didn't choose it because the checks and the partial-success handling would live in prose the agent reinterprets on each run.
- **Commit the SVG to the repository and link it.** The link outlives the worktree only if the commit stays on a branch nobody deletes, and each drawing needs its own push. In a private repository, the raw file URL needs a token that expires. We didn't choose this because an attachment needs neither a branch nor a push, and its access follows the repository's.
- **Separate code for issues and for PRs.** We didn't choose this because both send a file with alt text onto a body the tracker owns. The differences are in each backend's commands, which the tracker config already keeps apart by section.
- **Extend `create` and `edit` to take the file instead of adding a verb.** This is a level-3 choice and is recorded in `design/1090-attach-after-write.md`.

## Consequences

- The verb contract gains `attach` in both sections, taking `{id}`, `{file}`, `{alt}`, and `{body_file}`. The GitHub config maps it to `gh issue edit` and `gh pr edit` with `--attach`, and the `scaffold-tracker` skill's verb table lists it for both sections.
- A GitHub repository gets the verb when it upgrades wfctl, since the GitHub backend runs from wfctl's own package (`github-backend-is-built-in.md`). A repository with its own backend reports `unsupported` until its author adds the verb, and `wfctl issue create --attach` refuses there.
- An attach is a write, so wfctl logs every upload it runs. A drawing that shows is logged as the `issue-attach` or `change-attach` action, which counts as the attach done and can lift a hold on the step. Any other upload is logged as `issue-attach-unconfirmed` or `change-attach-unconfirmed`, since the tracker can rewrite the body even when the drawing doesn't show.
- The `writing-an-issue` skill's drawing rule sends a new SVG to `--attach` instead of a fallback form.
- PRs get the verb in this change. The line in `opening-a-change` that tells the agent to use it waits for #1109, which rewrites that skill, and lands as its own change.
- The file checks are not a security control. They catch files the tracker would reject or show broken, and they don't stop an agent from attaching an image that holds something it shouldn't. Attachments in a public repository can be viewed without signing in, the same as the body that references them.

## Log

- 2026-12-09  proposed    — #1090: an issue drawn with a new SVG can't carry it, and the maintainer chose attachments owned by wfctl over commit-and-link
- 2026-12-09  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/backend-tracker-attaches-drawings-data-flow.svg sha256:e916aa79160c
- 2026-12-10  amended     — security review: an upload that doesn't show can still rewrite the body, so the maintainer chose to log it as attach-unconfirmed
- 2026-12-10  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/backend-tracker-attaches-drawings-data-flow.svg sha256:e916aa79160c
