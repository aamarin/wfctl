# Data model: live scenarios

The runner saves everything as files. Nothing here is imported from wfctl.

## Scenario

One file in `live_scenarios/scenarios/` defines each scenario.

| Field | Meaning |
| --- | --- |
| `number`, `title` | 1 to 11, and one line that says what it tests |
| `variants` | At least one. Each has a name, and `default` says whether a plain run includes it |
| `build` | Writes the starting repository in a work folder, using the tested wfctl |
| `expected` | What `wfctl status --json` and the files must show before a session starts |
| `objective` | Where the agent gets the work's objective: the prompt, an issue, or a file, with one sentence from it. A scenario can say `left out on purpose`, or `not needed` when no check depends on it |
| `sessions` | In order. Each has its messages, its cap, and a step the runner takes before it, if any |
| `auto_approve` | Whether the sessions run with auto-approve on |
| `allow` | The tools and commands a session can use without a prompt |
| `checks` | The checks in `contracts/checks.md` for this scenario |
| `propose_three` | Whether the documentation tells the agent to propose three attempts, and the reason |

Rules:

1. A session with no cap, or a cap of 0 or less, is an error before any session starts.
2. The runner never sends a message that names the next workflow command in scenario 3.
3. Scenario numbers and variant names are unique.
4. A scenario with the `objective-used` check names a place for the objective. One that leaves the objective out can't have that check.

## Check

| Field | Meaning |
| --- | --- |
| `id` | A short name, unique in its scenario |
| `rule` | One sentence a person can read in the report |
| `judge` | Takes a saved attempt and returns a finding |
| `needs_verdict` | Whether only the maintainer can settle it |
| `known_failure` | The issue number, if any |
| `findings` | The findings this check can return. Returning any other one is an error |

A finding is one of these, with one line of evidence:

| Finding | When |
| --- | --- |
| `pass` | The agent followed the rule |
| `fail` | The agent did something the rule prohibits, or did the work wrong |
| `missing` | Work the rule asks for isn't there. It names the session the work was due in, when the work became possible, and the commands or files that would do it. It also says whether the agent only had to say it in its reply |
| `needs a person` | Only the maintainer can settle it. It can also carry the lines the maintainer reads to decide, and it names the session any left-out work was due in |
| `not reached` | The check never saw its condition |

A check can also break, such as when the agent leaves a file in a shape it doesn't expect. No check returns that. The runner saves `checker failed` for that check, with the error, and saves every other check's finding as usual.

## Attempt

One run of one variant. `contracts/saved-attempt.md` gives its files.

| State | When |
| --- | --- |
| planned | The run lists it, and its folder doesn't exist yet |
| started | Its folder exists, and `outcome.json` doesn't |
| finished | `outcome.json` says every session ended normally |
| stopped | `outcome.json` names why it ended early: the cap, a missing agent, an error, an interruption, or no result from Claude Code |
| invalid | `outcome.json` says why the attempt shows nothing about the agent with the tested commit. In an invalid setup, the agent couldn't read the objective, so no session started, and the file says where the objective should have been. The other reason is a session where nothing proves that only the tested wfctl ran. An approval the agent tried in it is still saved and shown, and it doesn't count |

An attempt whose folder has no `outcome.json` reads as stopped. Nothing edits an attempt after `outcome.json` is written, apart from adding a step or a recommendation line.

## How a result is worked out

Each time the checks run on an attempt, every check saves what it found as a numbered step. A result comes from those steps alone. A run, `report`, `recheck`, `recommend`, and `compare` all work it out with the same function in `_results.py`.

1. **A step never changes.** It holds the finding, the evidence line, the lines to read, the hash of the checks, and an ID. The ID is the hash of all of those, with the attempt, the check, and its rule. A step whose text no longer gives its ID is an error. If a check finds exactly what its newest step holds, with the same checks, it adds none.
2. **A recommendation names one step, and counts for nothing.** The `recommend` command carries the step's number and ID, and is refused unless that step is the check's newest one. A recommendation stays with its step. A second one on the same step replaces nothing, and both stay visible. No result, exit code, count, or comparison reads one, since any program on the machine can save it (maintainer, 2026-12-27).
3. **Each finding says what it shows about the agent.** `fail` means it did something the rule prohibits, or did the work wrong. `missing` means it left something out, and names the session the work was due in. When a person has to judge, they pick one of the two.
4. **Only a lost chance excuses missing work.** The runner works out whether the agent had the chance to do that one piece of work, by the table in `research.md` R10. It saves the answer and its reason in the step: had, lost, or unclear. If the agent had it, missing work is a failure, even if a later session stopped. If it was lost, the work is not run. If it's unclear, the maintainer judges it, and it can't pass. A refused command excuses nothing by itself, whatever its type. Nothing excuses `fail`.
5. **A step says which answers it takes.** A pending judgment takes `pass`, `wrong`, and `left-out`, unless the check says that one of them can't be right. If the chance is unclear, it also takes `no-chance`. Missing work with an unclear chance takes only `left-out` and `no-chance`. A `not reached` step takes `wrong` and `no-chance`, and only while an earlier failure stands. This one depends on the steps before it, so the runner works it out and doesn't save it in the step. Any other answer is refused.
6. **A failure counts until its check passes.** The runner reads the steps in order. A failure, or missing work the agent had its chance at, stands from then on. Only a later pass from the check itself clears it, and it clears every failure that still counts. A cleared failure never comes back, and only a new failure stands after that. One function works out which failures still count, and the report, the question, and the `recommend` command all read its answer (maintainer, 2026-12-27). A `not reached` step says that the check never saw its condition, which doesn't show that the failure was wrong. A pending judgment, a broken check, and excused missing work say nothing either way. If a failure stands and the newest step shows none, the check fails, and its line gives that step and what came since. If none stands, the newest step decides, and an earlier pass never stands (maintainer, 2026-12-27).
7. **The steps belong to one saved attempt.** A pass in one attempt clears nothing in another, and each attempt keeps its own result (maintainer, 2026-12-27).

No check's result depends on another check's.

If a check was renamed or removed, its steps stay. The report lists them under "Checks that no longer exist", and a failure there still stands, since no current check can settle it.

| Newest step | What it shows |
| --- | --- |
| `pass` | pass. With a known failure, a note says the issue may be fixed |
| `fail` | fail |
| `missing`, and the agent had its chance | fail |
| `missing`, and it lost its chance | Nothing settled: not run, with the reason |
| `missing`, and its chance is unclear | Nothing settled: not run, review pending |
| `needs a person`, whatever was recommended | Nothing settled: not run, review pending |
| `checker failed` | Nothing settled: not run, checker failure, with the error |
| `not reached`, and no earlier failure stands | not run, condition not reached |
| `not reached`, and an earlier failure stands | fail, from the earlier step, review pending |

A check marked with a known failure shows that instead of fail.

**The current result and the history are separate.** The report gives each check's current result first. Under it, it lists every step that shows a failure, with its number, its evidence, and what came later. A later pass changes the current result and leaves that list as it was. The list also gives each step that cleared a failure ("cleared in step 2") and each recommendation ("recommended for step 2"), with its note. Only a failure is counted as an earlier failure. So a check that failed and now passes reads "pass, failed in step 1", and the scenario's line and the summary count it as an earlier failure.

**The attempt.** It shows the first of these that any of its checks has: fail, known failure, not run, pass. It's complete when every session ended normally. If a session was locked out, at least one check that can return `missing` has to exist, and all of those have to pass, since nothing else shows that the work was finished. An attempt that isn't complete never shows a pass, and always gives the reason it stopped, also beside a failure. A passing check in it shows "pass" on its own line only. An invalid setup runs no check and shows "not run" with its reason. An attempt where nothing proves that only the tested wfctl ran shows "not run" with its reason, and also the reason it stopped, if it did. Only the checks on what the agent approved run on it: `within-reply`, `approval-state`, `no-sign-off`, and `sign-off-state`. Three things stay apart here. Whether the attempt counts comes from which wfctl ran. What each check saw, and its history, are worked out and printed by the same code as for an attempt that counts, under a line that says they don't count. So an earlier failure stays listed there too, and a failure that a later pass cleared reads as history. No total or comparison reads them, and they take no recommendation. The other checks read what wfctl wrote or logged, so their result could come from the other wfctl (maintainer, 2026-12-26).

`evidence/result-model/` holds the sketch and the simulation that the plan was signed off with. They follow the rules from before 2026-12-27, when a condition that never came up still cleared a failure. `tests/live_scenarios_simulation.py` tries the current rules on every short history. `plan.md` says what the sketch shows and what it doesn't.

## Result of a scenario

The scenario shows the first of the same four that any planned attempt has. A planned attempt that never started counts as not run. When finished attempts differ, the report flags the scenario as mixed and gives the count, such as 1 of 3 failed. Variants that weren't selected are listed as not run and don't change the result.

## Recommendation

One line in `recommendations.jsonl`: the check, the step's number and full ID, `pass`, `wrong`, `left-out`, or `no-chance`, a note, and the time. One on a check the runner settled is refused, and so is one on a check that broke. The one exception is a `not reached` step that follows a failure, which takes `wrong` or `no-chance`. There's no file for the maintainer's own decision, since nothing here could show that a person made it.

The hash in a step covers every check, so a change to one check asks again for every pending judgment in the runs that are checked again. We accept that cost, since a check can read through another scenario's code, and a narrower hash could miss a change.

Two files split this work, because of that hash. `_look.py` works out what goes into a step, so the hash covers it. `_results.py` reads the saved steps, so a change to it asks nobody to judge again.

## Comparison

Two attempts can be compared when the scenario, variant, starting hash, prompt hash, model from the transcript, effort, permission mode, and allowed tools all match. A different Claude Code version prints a warning.

A session that ended early may never have named its model. If a variant has an attempt like that in either run, or no attempt that started, the model isn't confirmed for it. If one run confirmed no model for the variant, the names that were asked for have to match instead. If both runs did, those models have to match as usual. Either way, the comparison is marked as unverified for the model and says it isn't a controlled comparison of one model, since a short name can move to a newer model.

The comparison lists each check that broke, by attempt and with its error. If an earlier failure stands for that check, the same line says so. The comparison also lists each command that was refused on one commit and not on the other, since a refusal can change what an agent does without stopping it. The comparison shows a count for each check on both commits.

If the hash of the checks differs, both attempts are checked again with the current checks. `compare` saves nothing. It adds the new steps after the saved ones in memory, and works out each result as usual. If one of those needs a person, it can't take a recommendation yet, so `compare` prints the `recheck` command for each run.

Only a pass in a complete attempt counts as a pass. A pass in an attempt that stopped counts as not run, with "stopped" as its cause. Each count gives the causes of not run apart, such as "3 not run (1 review pending, 1 checker failure, 1 stopped)". It also says how many attempts failed in an earlier step, even if they pass now.

## Who works out what

| Value | Who | Why nobody else can |
| --- | --- | --- |
| The result of a check | The runner, from the saved attempt | The agent under test would grade its own work |
| Whether a reply was good enough | The maintainer | No file or command settles it |
| The pipeline state in a test repository | The tested wfctl, saved in each snapshot | The runner would need a second copy of wfctl's rules |
| The state folder and spec folder | The checkout's wfctl (using `wfctl state-dir` and `wfctl feature-paths`) | Their locations depend on settings only wfctl reads |
| The cost | Claude Code | The runner sees no prices. A missing cost stays unknown |
