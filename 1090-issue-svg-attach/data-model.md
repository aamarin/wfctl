# Data model: 1090-issue-svg-attach

## Drawing

What the agent hands wfctl.

| Field | Rule |
| --- | --- |
| `file` | A path to an existing, non-empty file with the suffix `.svg`, `.png`, `.gif`, `.jpg`, or `.jpeg` (case-insensitive), at most 10 MB (10 × 1024 × 1024 bytes). |
| `alt` | Non-empty after stripping whitespace, with no newline, no `]`, and no `#`. A newline or `]` breaks the Markdown image syntax, and `#` separates the file from the alt text in the tracker's attach syntax. |
| `file` path | Holds no `#`, for the same reason. |
| `body` | Text holding exactly one Markdown image reference whose target resolves to `file`. A relative target resolves against the body file's folder when one was given, and against the current folder otherwise. Zero matching references, or two, is `invalid`. |

An SVG must start with `<svg` once leading whitespace, an XML declaration, comments, and a `DOCTYPE` are removed from its first 4 KB (research R10), so a mislabeled file is refused (test plan P3). A PNG, GIF, or JPEG is checked by its first bytes against its format's signature. A file of exactly 10 MB passes, and one byte more doesn't.

## Attach outcome

What wfctl reports, as `AttachResult(code, item, detail)`.

| Code | When | Exit |
| --- | --- | --- |
| `shown` | The body read back holds neither the original target nor the absolute path, and holds the alt text. | 0 |
| `invalid` | A Drawing rule failed. `detail` names the rule. No backend call ran. | 1 |
| `unsupported` | The section has no `attach`, or no `content`. No backend call ran. | 1 |
| `no-tracker` | No tracker is configured. | 1 |
| `bad-config` | The config can't be read, or `attach` or `content` is malformed. | 1 |
| `failed` | `attach` or the read-back exited non-zero. | 1 |
| `timeout` | `attach` ran past 120 seconds, or the read-back past 15. | 1 |
| `not-shown` | `attach` exited 0, but the read-back still holds a target or lost the alt text. | 1 |

`item` is the reference passed as `{id}`, or None when nothing was written. A usage error, such as `--alt` without `--attach`, exits 2 and runs nothing, as the other `wfctl issue` usage errors do.

## Order of a `create --attach`

1. Check the Drawing, then the section's `attach` and `content` entries. A failure ends here with nothing filed.
2. Run `create` with the body as given, capturing its stdout and still printing it.
3. If `create` exited non-zero, stop. When it printed a first non-blank line, report `failed` with that line as `item` and print the retry command, since the issue may exist (research R9). Otherwise exit with `create`'s own code, as today.
4. Take the first non-blank line `create` printed as `item`.
5. Run `attach` with `item`, then `content` with `item`, take the body after the first blank line (research R8), and compute the outcome.

`issue attach` and `change attach` without `--body-file` run `content` first and take the body the same way. Output with no blank line is `failed` with the detail "content printed no body", and nothing is uploaded.

In step 3, `item` comes from `create`'s stdout only, never its stderr, and the output says the issue "may have been filed", since wfctl can't confirm it.

## Where the actions are recorded

`attach` in `_attach.py` calls `wrote("attach")` once, only when the outcome is `shown`. The issue command passes the existing recorder, which writes `issue-attach`. The change command passes a recorder that writes `change-attach`.

`edit --attach` runs the same steps with `edit` in place of `create`, and `item` is the id the agent gave.
