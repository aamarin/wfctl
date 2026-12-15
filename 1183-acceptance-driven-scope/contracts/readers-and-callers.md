# Contract: what reads the scope state

## Session report

A fourth read joins the report's pool when `agreed-scope.md` or `scope-changes.md` exists. `Notices` gets one line, of kind `scope`:

1. `changed`: "issue #N changed since <date> and nobody has settled it, so run `wfctl scope check`".
2. `unknown`, whether the tracker didn't answer or a file doesn't match its record: the check's own line.

No other state adds a notice. `Readers` gets its own `scope` entry that returns the state, since the pool's `tracker` reader strips trailing newlines and would change the id. The `--json` payload gains a `scope` key with the state and the issue text's id.

## Resume

When either of those files exists, `wfctl resume` prints the check's lines under its own for `changed` and `unknown`, and prints nothing for the other states. For `changed` it adds `settle this before <next command>`. Its exit code and what it records don't change. `speckit-orchestrate` step 3 tells the agent what to do with that line.

## Pre-open

`CHECKS` gains `("agreed-scope", agreed_scope)`. The subject is `agreed scope changed`, `agreed scope not recorded`, or `agreed scope not checked`, so a body that only mentions the agreed scope doesn't count as naming the problem.

| State | Problem |
| --- | --- |
| `matches`, `settled`, `not-applicable` | none |
| `changed` | `fix`, with the check's lines |
| `unrecorded`, `unknown` | `person`, with the check's lines |

## Check-body

`check-body` reports each `editorial`, `amended`, and `declined` row whose reason the body doesn't carry, after whitespace is collapsed. A row that a newer row for the same text replaced isn't reported. It reads only `scope-changes.md`, never the tracker.

## Skills and commands

| File under `wfctl/agents/` | Change |
| --- | --- |
| `skills/resolving-engineering-findings/SKILL.md` | A first step that runs the check and names the agreed outcome, the findings table of FR-014, the smallest set of checks for a fix, and when to stop |
| `skills/resolving-engineering-findings/references/agreed-scope.md` | How to settle a change: when to call it editorial and when to ask, how to have the maintainer take an unwanted part out of the issue, what counts as the maintainer's decision, what to do after an amendment, and what to do for each state that isn't a match |
| `skills/test-planning/SKILL.md` and `references/plan-contract.md` | Run `wfctl scope save`, then the check. `Inputs` lists `agreed-scope.md` in place of the issue, and an existing issue row still counts. |
| `skills/speckit-orchestrate/SKILL.md` | One line in step 3: when `wfctl resume` prints an unsettled change, settle it by the reference, check with `wfctl scope check`, and then go on to step 4. It doesn't run `wfctl resume` again, since wfctl counts each run that changes nothing toward a stall. wfctl wrote this skill, and #1181 edits it too, so the two branches agree on the line before either merges |
| `commands/test-planning.md` | Grants |
| `commands/speckit.analyze.md`, `commands/speckit.implement.md`, `skills/design-passes/SKILL.md` | Run the check first, and settle a change by the reference above |
| `commands/pre-open.md`, `skills/opening-a-change/SKILL.md` | Give every agreed criterion as met with its evidence, or open. List each editorial, amended, and declined outcome with its reason, and who decided the last two |

`resolving-engineering-findings` gets its own `allowed-tools` line with the grants below, so a command that loads it, such as `/plan-review`, needs no edit. Each other file that lists grants gains `Bash(wfctl scope check*)`, `Bash(wfctl scope save*)`, and `Bash(wfctl scope record*)`, since any of them can meet a branch with nothing recorded.

## What the agent does in each state

The settling reference holds this table.

| State | The agent |
| --- | --- |
| `matches`, `settled`, `not-applicable` | Continues |
| `changed` | Records an editorial edit and continues, or asks the maintainer and waits |
| `unrecorded` | Runs `wfctl scope save`. If it refuses, asks the maintainer |
| `unknown`, the tracker didn't answer or can't print an issue's text | Continues and tells the user. The next step and pre-open check again |
| `unknown`, the scope doesn't match its record | Asks the maintainer, since only an amendment clears it |
| `unknown`, a file is missing or a row can't be read | Follows the recovery the message names. When that's the maintainer's choice, asks |
