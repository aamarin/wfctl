# Research: 1090-issue-svg-attach

## R1. GitHub renders an attached SVG inline

- Decision: attach through `gh --attach`, as the maintainer chose.
- Rationale: test issue #1113, filed with `gh issue create --attach`, rewrote `![alt](./test-drawing.svg)` to `https://github.com/user-attachments/assets/<uuid>`. The rendered body shows an `<img>` with the alt text, and the signed URL serves `content-type: image/svg+xml`.
- Alternatives considered: commit and link, which the maintainer set aside (`design.md`, Variations considered).

## R2. How `gh` matches the body reference on an edit

- Decision: wfctl writes the body to a temporary file, with the reference that resolves to the drawing replaced by the drawing's absolute path, and passes the same absolute path to `--attach`.
- Rationale: on #1113, `gh issue edit --body-file <tmp> --attach '<abs path>#<alt>'` rewrote an absolute-path reference to an uploaded asset and kept the alt text written in the body. An absolute path removes any question of which directory a relative reference resolves against, since the temporary body file lives in a different directory from the drawing.
- Alternatives considered: write the temporary body file next to the drawing so a relative reference still resolves. We didn't choose this because it writes a file into the user's working tree, and a crash leaves it there.

## R3. How a dangling reference renders

- Decision: an attach that fails after the write leaves the reference in the body, and wfctl reports it.
- Rationale: on #1113, `![Edit check: missing file](./missing.svg)` rendered as `<img src="./missing.svg" alt="Edit check: missing file">`, so a reader sees a broken image with its alt text rather than no sign of the drawing.

## R4. How `attach` finds the issue `create` just filed

- Decision: `create`'s first non-blank stdout line is the new item's reference, and wfctl passes it unchanged as `{id}` to `attach` and `content`.
- Rationale: wfctl never parses a tracker's vocabulary (`tracker-reads-report-failure.md`). The GitHub create script prints the issue URL first, and `gh issue edit` and `gh issue view` take a URL wherever they take a number. A custom backend whose `create` prints something its own `attach` can't take reports `failed`, and the retry command names the reference so a person can see why.
- Alternatives considered: parse the number out of the URL. We didn't choose this because it teaches wfctl GitHub's URL shape.

## R5. Timeouts

- Decision: `attach` runs with a 120-second timeout, and the read-back uses the existing 15-second `_READ_TIMEOUT`.
- Rationale: an upload of up to 10 MB can take longer than a read. Write verbs run with no timeout today, which is acceptable for a person typing them, but an unattended agent waiting on an upload with no bound has no way to report `timeout`.

## R6. Which section holds `content` for a PR

- Decision: `ALLOWED_CHANGES` gains `content` with `{id}`, and the GitHub config maps it to `gh pr view {id} --json title,body --jq '.title + "\n\n" + .body'`, the same shape as the issue side.
- Rationale: FR-004 requires a read-back verb in the section the command uses, and `changes` has none today.

## R8. Reading the body without the title

- Decision: wfctl takes the body as everything after the first blank line of `content`'s output, and uses that both for the body an `attach` with no `--body-file` sends and for the read-back.
- Rationale: `content` prints the title, a blank line, and the body, which is the verb's own contract in `ALLOWED` and the GitHub config's `jq` expression. A title holds no newline, so the first blank line always ends it. Sending the whole output as the body would put the title into the body on every retry (plan review PR-010).
- Alternatives considered: a new `body` verb that prints only the body. We didn't choose this because each backend would map a second read for a split `content` already defines.
- Output with no blank line breaks the verb's contract. wfctl reports it as `failed` with the detail "content printed no body", and an `attach` with no `--body-file` stops before uploading, so a retry never sends a truncated body.

## R9. A `create` that files the issue and still exits non-zero

- Decision: when `create` exits non-zero but printed a first line, wfctl doesn't run `attach`. It reports `failed` with that line as the item, and prints the retry command, since the issue may exist.
- Rationale: the GitHub create script files the issue, prints its URL, and then exits 1 when it can't read the repository's projects (plan review PR-011). Attaching after a failed `create` would act on an item wfctl can't confirm, while dropping the line would hide an issue that was filed.

## R10. The SVG check

- Decision: an SVG passes when, after removing leading whitespace, an XML declaration, comments, and a `DOCTYPE` from its first 4 KB, the text starts with `<svg`.
- Rationale: drawing tools often write a comment or a `DOCTYPE` before the root element (plan review PR-016), and a regex over a bounded prefix doesn't parse untrusted XML.

## R11. The temporary body file

- Decision: wfctl writes it with `tempfile.mkstemp` (mode 0600) and removes it in a `finally`, whatever the attach did.
- Rationale: a draft body can hold a security finding, and the system temp folder is shared (plan review PR-015). `--security` keeps its meaning: `issue create --security --attach` and `issue edit --security --attach` refuse before anything runs, as today, and `issue attach` and `change attach` take no text of their own, so they don't take `--security`.

## R7. Where the code lives

- Decision: a new `wfctl/tracker/_attach.py` holds the checks, the temporary body, the backend calls, and the outcome. `wfctl/tracker/__init__.py` re-exports `attach`, `check_drawing`, and `AttachResult`. `cli.py` wires the options.
- Rationale: the tracker package is the translation layer the issue and change commands already share, and the check function has to be the one both call (test plan P4). A shared package may import no context, so the outcome is reported through a `wrote` callback the way `dispatch` does.
- Alternatives considered: put it in `_tracker.py`, which is already 800 lines and holds config resolution, not an operation built on top of it.
