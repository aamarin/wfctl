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

`check-body` reports each `editorial`, `amended`, and `declined` row, and each `agreed` row decided by anyone other than `agent`, whose reason the body doesn't carry, after whitespace is collapsed. A row that a newer row for the same text replaced isn't reported. It reads only `scope-changes.md`, never the tracker.

## Skills and commands

| File under `wfctl/agents/` | Change |
| --- | --- |
| `skills/resolving-engineering-findings/SKILL.md` | A first step that runs the check and names the agreed outcome, the findings table of FR-014 with its limit on what the agent fixes without asking, the smallest set of checks for a fix, and when to stop. Step 1, the checking step, says when to open the convergence reference, in five situations: before recommending a round or any other verification that isn't required, when corrections have caused two material defects, when the rounds ran out with commits unread or a check still misses cases, when correction history is missing, and when an unresolved finding, approval, or dependency might hold work. `/plan-review` already follows step 1 by name. Step 1 also gains FR-038, beside its line about reading the whole set first. Section 4 item 6 of `/plan-review` contradicts FR-038 for a blocker that cites only the test plan, and #1190 changes that line. FR-031's sentence goes beside the findings table. FR-040's likelihood, responsibility, and hardening rules join the limits under that table in step 2, and its rule on accepted limitations goes in step 3. FR-014's four added rules go in these places: looking for the requirement and tracking an out-of-scope defect in step 2, holding only the findings that depend on a scope decision in the first step, and what each row names in step 8. The first step's sentence about settling the scope before judging any finding goes away, since it contradicts the second rule. Step 4 gains one sentence for FR-041: when a fix covers the reported example and another path still breaks the same promise, read which assumption failed in `references/reassessment.md` before the next fix, even when the count is below two |
| `skills/resolving-engineering-findings/references/agreed-scope.md` | How to settle a change: when to call it editorial and when to ask, how to have the maintainer take an unwanted part out of the issue, what counts as the maintainer's decision, what to do after an amendment, and what to do for each state that isn't a match |
| `skills/resolving-engineering-findings/references/delivery-convergence.md` | FR-027 to FR-035, FR-037, and FR-039: the parts of a recommendation, the options, the reassessment questions, judging a check that still misses cases, and missing correction history. It also has the agent name the failure the current evidence can't distinguish before it recommends any verification that no rule requires, and correct the weak test or criterion instead of expanding the plan (FR-027, FR-029). When the review rounds run out and some commits haven't been read, it judges those commits by what a missed defect could cause, and treats authorizing a review and accepting the commits as two decisions (FR-032, FR-035). When something is unresolved, it names the work that has to wait and the work that goes on (FR-039). It names `From fixes` as a source for the count, with its limits. It also says where a delivery reassessment is recorded: a `### Delivery` subsection under `## Reassessment` in `plan.md` before code, and afterward the body of the commit that carries it out, under a `Delivery reassessment` line and with no `Reassessed` trailer. If nothing is committed, it goes under `## In Flight` in the handoff. It links to `reassessment.md` for the question about which component owns the rule |
| `skills/resolving-engineering-findings/references/reassessment.md` | Two questions: which component should own the rule, and whether the evaluation is larger than the outcome needs. Then FR-041's question about which assumption failed, with its four choices and the #1258 and #1263 examples |
| `skills/test-planning/references/implementing-the-plan.md` | FR-036: before escalating a test-order exception, show that the assertion fails without the behavior. If neither the replay nor `wfctl fault run` can show it, the page's current path stays: record why, and escalate with no failure to show |
| `commands/speckit.implement.md`, `skills/design-passes/SKILL.md` | Gain `Bash(wfctl fault run*)`, since both use that page |
| `commands/speckit.implement.md` | A "Find the work that has to wait" section before the first task, which sends the agent to the convergence reference when something is unresolved (FR-039) |
| `skills/test-planning/SKILL.md` and `references/plan-contract.md` | Run `wfctl scope save`, then the check. `Inputs` lists `agreed-scope.md` in place of the issue, and an existing issue row still counts. |
| `skills/speckit-orchestrate/SKILL.md` | One line in step 3: when `wfctl resume` prints a scope line, do what the reference says for that state, check with `wfctl scope check`, and then go on to step 4 unless the reference says to wait. It doesn't run `wfctl resume` again, since wfctl counts each run that changes nothing toward a stall. #1181's session agreed to the line on 2026-12-15, since it edits only step 5 |
| `commands/test-planning.md`, `commands/speckit.orchestrate.md`, `commands/pre-open.md` | Grants |
| `commands/speckit.analyze.md`, `commands/speckit.implement.md`, `skills/design-passes/SKILL.md` | Run the check first, and settle a change by the reference above |
| `skills/pre-open/SKILL.md` | Before the checks, go through every agreed criterion. Step 4 says that the agent can settle `agreed scope not recorded` by running `wfctl scope save`, and then runs `wfctl pre-open` again |
| `skills/pre-open/SKILL.md`, `skills/opening-a-change/SKILL.md` | Give every agreed criterion as met with its evidence, or open. List each editorial, amended, and declined outcome with its reason, and who decided the last two. List a first save the maintainer decided the same way |

`resolving-engineering-findings` gets its own `allowed-tools` line with the grants below, so a command that loads it, such as `/plan-review`, needs no edit. Each other file that lists grants gains `Bash(wfctl scope check*)`, `Bash(wfctl scope save*)`, and `Bash(wfctl scope record*)`, since any of them can meet a branch with nothing recorded.

## What the agent does in each state

The settling reference holds this table.

| State | The agent |
| --- | --- |
| `matches`, `settled`, `not-applicable` | Continues |
| `changed` | Records an editorial edit and continues, or asks the maintainer and waits. It asks with `wfctl ask --from <file>`, which holds the run until the maintainer replies (#1104) |
| `unrecorded` | Runs `wfctl scope save`. If it refuses, asks the maintainer. If it can't read the issue, `/test-planning` stops and reports it, as its plan contract already says, and any other caller continues and tells the user |
| `unknown`, the tracker didn't answer or can't print an issue's text | Continues and tells the user. The next step and pre-open check again |
| `unknown`, the scope doesn't match its record | Asks the maintainer, since only an amendment clears it |
| `unknown`, `agreed-scope.md` or `scope-changes.md` is missing, or a row can't be read | Asks the maintainer whether to restore the files from the spec store or replace them with `wfctl scope save`. It deletes nothing |
| Any, and `wfctl scope record` can't read the issue | Writes the outcome, the issue text's id, the reason, who decided, and where under the handoff's `## In Flight`, and follows the decision. It records the outcome once a check prints the same id. If the id differs, it settles the new text from the start. After a restart, it judges an editorial edit again, and asks the maintainer again about the others, since the handoff is another session's report |
