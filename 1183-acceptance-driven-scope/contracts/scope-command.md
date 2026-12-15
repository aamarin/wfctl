# Contract: `wfctl scope`

## `wfctl scope check`

Compares the live issue with the saved scope. It writes nothing.

| State | First line | Exit |
| --- | --- | --- |
| `matches` | `✓ scope: issue #1039 matches the agreed scope` | 0 |
| `settled` | `✓ scope: issue #1039 changed, recorded as editorial on 2026-12-14` | 0 |
| `changed` | `✗ scope: issue #1039 changed since 2026-12-14` | 1 |
| `unrecorded` | `⚠ scope: no agreed scope is recorded for this branch` | 2 |
| `unknown` | `⚠ scope: couldn't read issue #1039 (timeout), so a change is unknown` | 2 |
| `not-applicable` | `ℹ scope: this branch names no issue, so there is nothing to compare` | 2 |

1. `changed` then prints each line removed since the last judged text after `- ` and each added line after `+ `, indented four spaces.
2. If the last judged text isn't the agreed one, `changed` then prints `an amendment takes in all of this:` and every line that differs from the agreed scope, in the same form. `changed` ends with `settle it: resolving-engineering-findings, references/agreed-scope.md`.
3. `changed`, `settled`, and a scope that doesn't match its record also print `issue text: <id>`, the id `record` needs, when the issue can be read.
4. `unrecorded` then prints `run: wfctl scope save`.
5. A non-printing character prints as an escape. Nothing in the issue is read as rich markup.

## `wfctl scope save`

Saves the live issue as the agreed scope.

1. With nothing recorded, it writes the three files and exits 0.
2. With a scope already recorded, it changes nothing, says so, and exits 0.
3. When the issue can't be read, or the tracker prints nothing, it writes nothing and exits 2.
4. With nothing to compare, it writes nothing, says so, and exits 0.
5. With nothing recorded, if `test-plan.md` has a row for this issue whose id isn't the live one, or any row for `agreed-scope.md`, it writes nothing and exits 1. It says that the issue changed since the plan was written, or that an earlier record was lost, and that the maintainer decides. With `--by <name>`, `--where "<place>"`, and `--reason "…"`, it saves the live text and the row holds all three. With only some of them, a placeholder, or `agent` as the name, it refuses. If the issue changed and the maintainer doesn't want what was added, they take it out of the issue, and `save` then finds the id in the plan's issue row.
6. If only one of `agreed-scope.md` and `scope-changes.md` exists, or a row can't be read, it writes nothing and exits 1, names the file, and says that the maintainer decides. With the three options in item 5, it replaces all three files. If only `judged-scope.md` is missing, a scope is recorded and item 2 applies.

## `wfctl scope record <outcome>`

```
wfctl scope record editorial --issue-text <id> --reason "…"
wfctl scope record amended   --issue-text <id> --reason "…" --by <name> --where "<place>"
wfctl scope record declined  --issue-text <id> --reason "…" --by <name> --where "<place>"
```

It reads the issue again, then refuses and writes nothing (exit 1) when:

1. The outcome isn't one of the three.
2. The reason is empty or a placeholder such as `<why>`.
3. `amended` or `declined` has no `--by` or no `--where`, either is empty or a placeholder, or `--by` is `agent`.
4. `editorial` has any option but `--issue-text` and `--reason`.
5. `--issue-text` isn't the live issue's id. It says to run `wfctl scope check` again.
6. The state is `matches`.
7. Nothing is recorded. It names `wfctl scope save`.
8. The scope doesn't match its record, and the outcome isn't `amended`.
9. `agreed-scope.md` or `scope-changes.md` is missing, or a row can't be read. It names the file and says that the maintainer decides.
10. The outcome is `editorial`, and the newest row for this text is `declined`.

An issue that can't be read exits 2 and writes nothing. `amended` then says that the agreed scope changed, so the agent checks the test plan and whatever was built from it.

An edit the maintainer wants only part of isn't recorded until the issue holds only the part they want. wfctl can't tell which lines they meant, so the settling reference has the agent ask for that edit.
