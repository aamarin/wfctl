# Data model: Acceptance-driven scope

The three files are in the folder `wfctl feature-paths` names.

## Agreed scope: `agreed-scope.md`

The issue's title and body, as `tracker.run_verb` returns the `content` verb's output, encoded as UTF-8. It has no header, since a header would change the hash. Only `save` and an `amended` outcome write it.

## Last judged text: `judged-scope.md`

The issue text the newest row covers, in the same form. Every command that adds a row writes it. If its id isn't the newest row's, the difference is taken from `agreed-scope.md` instead.

## Scope outcomes: `scope-changes.md`

A title, then one table. A new row goes at the end, and no row is edited or removed.

| Column | Holds | Rule |
| --- | --- | --- |
| Date | `YYYY-MM-DD` | the day it was recorded |
| Issue text | 40-character blob id | the text this outcome covers |
| Outcome | `agreed`, `editorial`, `amended`, or `declined` | the first row is always `agreed` |
| Decided by | a name | `agent` for `editorial`, and for `agreed` unless `save` was given a name. Given for the others |
| Where | a place | `issue #N` for `agreed` unless `save` was given a place, `session` for `editorial`, given for the others |
| Reason | one line | given for the three `record` outcomes. given to `save` together with a name. Without one, `save` writes `first recording`. Never empty. In every column, a pipe is escaped and a newline becomes a space |

## How the state is worked out

The first rule that holds decides.

| # | Condition | State |
| --- | --- | --- |
| 1 | The folder's name has no issue key, or the repository has no tracker | `not-applicable` |
| 2 | Neither `agreed-scope.md` nor `scope-changes.md` exists | `unrecorded` |
| 3 | Only one of those two exists, a row can't be read, or the scope's id isn't the id in the newest `agreed` or `amended` row | `unknown`, naming the file |
| 4 | The `content` read gave no text | `unknown`, with the read's code |
| 5 | The live id is the scope's id | `matches` |
| 6 | A row after the newest `agreed` or `amended` row has the live id | `settled`, with the newest such row |
| 7 | Otherwise | `changed`, with the difference from the last judged text, and from the scope when that's a different text |

## Transitions

| Command | Allowed when | Writes |
| --- | --- | --- |
| `save` | `unrecorded`, and the test plan has no row for `agreed-scope.md` and no row for this issue with another id. With `--by`, `--where`, and `--reason`, any `unrecorded` branch, and one where a file is missing or a row can't be read | all three files, with an `agreed` row |
| `record editorial`, `record declined` | `changed` or `settled`. `editorial` isn't allowed when the newest row for that text is `declined` | `judged-scope.md`, then one row |
| `record amended` | `changed`, `settled`, or a scope that doesn't match its record (below) | `agreed-scope.md` and `judged-scope.md`, then one row |

Each command writes the text files first and its row last. If one stops in between, the next check still gives a safe answer:

| Stopped | What the next check says | Recovery |
| --- | --- | --- |
| `save` | `unknown`, since `scope-changes.md` is missing | The maintainer decides, as below |
| `record amended` | `unknown`, since the scope doesn't match its newest row | Run the same command again |
| `record editorial`, `record declined` | `changed`, with the difference from `agreed-scope.md`, since `judged-scope.md` isn't the newest row's text | Run the same command again |

When `agreed-scope.md` or `scope-changes.md` is missing, or a row can't be read, no `record` command runs, and the agent deletes nothing. The message names the file. The maintainer decides between restoring the files from the spec store and replacing them with `save`, `--by`, `--where`, and a `--reason` that says what was lost. A first save that stopped partway looks the same, so it's handled the same way.

## The branch's scope

`agreed-scope.md` is exactly what the branch delivers. Nothing else has to be read beside it. A requirement the maintainer declined isn't in it, because only an amendment writes it.

An amendment saves the whole issue. If the issue still holds something declined, the maintainer takes it out of the issue first, or moves it to its own issue. If they now want it, the amendment takes it in.
