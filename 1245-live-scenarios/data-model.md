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
| `missing` | Work the rule asks for isn't there |
| `needs a person` | Only the maintainer can settle it |
| `not reached` | The check never saw its condition |

## Attempt

One run of one variant. `contracts/saved-attempt.md` gives its files.

| State | When |
| --- | --- |
| planned | The run lists it, and its folder doesn't exist yet |
| started | Its folder exists, and `outcome.json` doesn't |
| finished | `outcome.json` says every session ended normally |
| stopped | `outcome.json` names why it ended early: the cap, a missing agent, an error, an interruption, or no result from Claude Code |
| invalid | `outcome.json` says why the attempt shows nothing about the agent with the tested commit. In an invalid setup, the agent couldn't read the objective, so no session started, and the file says where the objective should have been. The other reason is a session that used another wfctl |

An attempt whose folder has no `outcome.json` reads as stopped. Nothing edits an attempt after `outcome.json` is written, apart from adding a results file or a verdict line.

## Result of an attempt

Each check gets one result:

| Finding | Known failure on the check | Result |
| --- | --- | --- |
| pass | no | pass |
| pass | yes | pass, with a note that the issue may be fixed |
| fail | no | fail |
| fail | yes | known failure |
| missing, and the session wasn't stopped | no | fail |
| missing, and the session wasn't stopped | yes | known failure |
| missing, and the session was stopped | either | not run, with the reason it stopped |
| needs a person, no verdict | either | not run, review pending |
| needs a person, verdict of pass | either | pass |
| needs a person, verdict of fail | no | fail |
| needs a person, verdict of fail | yes | known failure |
| not reached | either | not run, condition not reached |

A verdict on a check the runner settled is refused, so a verdict can't clear a failure.

The attempt shows the first of these that any of its checks has: fail, known failure, not run, pass. An invalid attempt runs no check. It shows "not run" with its reason, such as "invalid setup", and never a pass or a failure. That holds even when the agent broke a rule in a session that used another wfctl, since the failure would count against a commit that session didn't test. A stopped attempt adds "not run" with its reason, so it never shows a pass. Something the agent did that the rule prohibits is still a failure, since it happened before the stop. Work the agent hadn't done yet isn't. A refused command adds "not run" the same way, but only when it stopped the session from going on (R10). Every refused command is listed either way.

## Result of a scenario

The scenario shows the first of the same four that any planned attempt has. A planned attempt that never started counts as not run. When finished attempts differ, the report flags the scenario as mixed and gives the count, such as 1 of 3 failed. Variants that weren't selected are listed as not run and don't change the result.

## Verdict

One line in `verdicts.jsonl`: the check, the check's `rule` sentence as the maintainer read it, `pass` or `fail`, a note, and the time. A verdict counts only while the check's `rule` is still that sentence. If the sentence changed, the check reads as review pending, and the report shows the old verdict with the old sentence. A later line replaces an earlier one for the same check, and both stay in the file.

## Comparison

Two attempts can be compared when the scenario, variant, starting hash, prompt hash, model from the transcript, effort, permission mode, and allowed tools all match. A different Claude Code version prints a warning. The comparison also lists each command that was refused on one commit and not on the other, since a refusal can change what an agent does without stopping it. The comparison shows a count for each check on both commits.

If the hash of the checks differs, both attempts are checked again with the current checks. The new results go in their own file, and the report shows both.

## Who works out what

| Value | Who | Why nobody else can |
| --- | --- | --- |
| The result of a check | The runner, from the saved attempt | The agent under test would grade its own work |
| Whether a reply was good enough | The maintainer | No file or command settles it |
| The pipeline state in a test repository | The tested wfctl, saved in each snapshot | The runner would need a second copy of wfctl's rules |
| The state folder and spec folder | The checkout's wfctl (using `wfctl state-dir` and `wfctl feature-paths`) | Their locations depend on settings only wfctl reads |
| The cost | Claude Code | The runner sees no prices. A missing cost stays unknown |
