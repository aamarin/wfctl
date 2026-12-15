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
2. If the last judged text isn't the agreed one, `changed` then prints `an amendment takes in all of this:` and every line that differs from the agreed scope, in the same form. Two more lines follow in every case: `issue text: <id>`, the id `record` needs, and `settle it: resolving-engineering-findings, references/agreed-scope.md`.
3. `unrecorded` then prints `run: wfctl scope save`.
4. A non-printing character prints as an escape. Nothing in the issue is read as rich markup.

## `wfctl scope save`

Saves the live issue as the agreed scope.

1. With nothing recorded, it writes the three files and exits 0.
2. With a scope already recorded, it changes nothing, says so, and exits 0.
3. When the issue can't be read, or the tracker prints nothing, it writes nothing and exits 2.
4. With nothing to compare, it writes nothing, says so, and exits 0.
5. If `test-plan.md` has a row for this issue or for `agreed-scope.md` whose id isn't the live one, it writes nothing and exits 1. It says the issue changed since the plan was written, and that the maintainer decides. With both `--by <name>` and `--where "<place>"`, it saves the live text and the row holds both. With only one of them, or a placeholder, it refuses. If the maintainer doesn't want what was added, they take it out of the issue, and `save` then finds the id it expects.

## `wfctl scope record <outcome>`

```
wfctl scope record editorial --issue-text <id> --reason "…"
wfctl scope record amended   --issue-text <id> --reason "…" --by <name> --where "<place>"
wfctl scope record declined  --issue-text <id> --reason "…" --by <name> --where "<place>"
```

It reads the issue again, then refuses and writes nothing (exit 1) when:

1. The outcome isn't one of the three.
2. The reason is empty or a placeholder such as `<why>`.
3. `amended` or `declined` has no `--by` or no `--where`, or either is empty or a placeholder.
4. `editorial` has any option but `--issue-text` and `--reason`.
5. `--issue-text` isn't the live issue's id. It says to run `wfctl scope check` again.
6. The state is `matches`.
7. Nothing is recorded. It names `wfctl scope save`.
8. The scope doesn't match its record, and the outcome isn't `amended`.
9. A file is missing or a row can't be read. It names the file and the two recoveries in data-model.md.
10. The outcome is `editorial`, and the newest row for this text is `declined`.

An issue that can't be read exits 2. `amended` then says that the agreed scope changed, so the agent checks the test plan and whatever was built from it.

An edit the maintainer wants only part of isn't recorded until the issue holds only the part they want. wfctl can't tell which lines they meant, so the settling reference has the agent ask for that edit.
