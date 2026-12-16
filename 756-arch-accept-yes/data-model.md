# Data model: Accept several records with one approval

No stored format changes. A record keeps its frontmatter and its `Log`, and the accept still changes the `status` line and adds one `Log` line.

## What one run holds in memory

| Value | What it holds | Lives until |
| --- | --- | --- |
| Records | Every record as loaded, with this run's results applied as each check passes: a status, and the `superseded` line on an older record | The checks end |
| Checked record | The record, which of the three cases applies, the drawing note to print, and its text and drawing fingerprints as read from the files | Its write ends |
| Result | `done`, `not written` with the reason, or `predecessor unmarked` | The count prints |

## The three cases

| The record is | The write adds | Its status |
| --- | --- | --- |
| proposed | an `accepted` line | becomes `accepted` |
| accepted, and amended since | another `accepted` line | stays `accepted` |
| accepted, and its drawing changed since | a `redrawn` line | stays `accepted` |

Any other record fails the check.

## The approval wording

| How it ran | Text after the dash |
| --- | --- |
| The user's own terminal, with `--yes` | `confirmed with --yes at a terminal` |
| No terminal, under Claude Code | `approved at the permission prompt` |
| `agent-accept` | the agent's marker, unchanged |

A terminal takes priority. If Claude Code's variable is set in the user's own terminal, the run still needs `--yes` and gets the terminal wording.

## Rules

1. A repeated name counts once, at its first position.
2. The accepted and outstanding names together are always the full list of names, in order.
3. The count's second number is how many different records were named.
