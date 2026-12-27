# Trial: how often agents list the tests a change puts at risk

Prepared 2026-12-26 and updated 2026-12-27. Opening the trial's PR and starting it live each need the maintainer's approval.

The current plan is in the `949-test-list-trial` spec folder, in `plan.md`, `spec.md`, and `research.md`. If that plan and this one differ, that plan applies. On 2026-12-27, it changed four things here:

1. The script and its report measure token cost, instead of someone tallying it by hand.
2. The 20 extra full runs are dropped. The report looks for missed failures in the runs that happen anyway.
3. A progress check replaces the interim report on day 3. It shows the count and the cost, and never the participation rate.
4. $5 is a hard ceiling, so we expect about 30 counted runs instead of 100. An answer takes two steps and costs about $0.13 at list price. The earlier estimate assumed one step at $0.04.

The trial shows whether agents list at-risk tests often enough, and cheaply enough, for the deferred part of #949 to pay off. It doesn't change what any run tests. `changed_tests.py` isn't edited, nothing reads the lists during a run, and the full `wfctl verify` before a PR stays the same.

## Which form the trial uses

Agents save the list with a command, not in the commit message. The maintainer approved this on 2026-12-26, and approved writing and testing the script. Opening its PR and starting the trial still need separate approval.

A commit-message rate wouldn't reliably predict the rate for a saved list, because the agent does a different thing at a different time:

| | Line in the commit message | Saved with a command |
| --- | --- | --- |
| When | While committing, before later commits exist | Right before the light run |
| What the agent sees | Nothing extra | Every changed file and the tests already selected |
| Several commits | Each needs its own line, or the last one speaks for all. 69% of light runs follow two or more commits | One list covers them all |
| Extra step | None | One command, which a host may ask permission for |
| After an amend or a squash | The old line stays | The list stops counting if the code changed |

The commit line needs no extra step, so its rate could be higher. It's also written before the agent knows it's about to verify, so its rate could be lower. We can't tell which one wins without measuring both.

Measuring both isn't practical in 100 runs. An agent asked for one is reminded of the other, so each branch could use only one form. That leaves about seven branches for each, which shows only a gap of 20 to 30 points or more.

So the trial uses the form we'd build. A small script, `.github/scripts/tests_at_risk.py`, prints the changed files and the tests already selected, and saves the agent's list in the branch's state folder. If wfctl stores the list later, the agent still runs one command at the same moment, and only the command's name changes.

This costs a small script with its own test, which the commit-line form wouldn't need. Both are removed when the trial ends.

## What agents are asked to do

`AGENTS.md` gains this text for the length of the trial:

> Before `wfctl verify --light`, commit your work and run `uv run python .github/scripts/tests_at_risk.py` with the test files your changes could break beyond the ones it lists, or `none`. This is a trial for #949, and it doesn't change which tests run.

## Which runs count

- A light run counts when its branch has the instruction, something changed since the last passing run, and the tree is clean. Branches that haven't merged the instruction yet are left out.
- The trial ends at 100 counted runs or $5 of added tokens, whichever comes first. We expect the $5 to end it at about 30 runs, after 1 to 4 days. The script pauses the trial by itself before the cost passes $5.
- A progress check each day shows the counted runs and the cost. It never shows the participation rate.

## What it measures

| Measure | How |
| --- | --- |
| Participation rate | Counted runs with a list saved for that exact code, out of all counted runs |
| Valid and invalid lists | A list is invalid when it names something that isn't a test file at that commit, puts `none` beside a name, or was saved for other code |
| Explicit `none` | Reported apart from a missing list |
| Added test files | Named files that name matching didn't select |
| Useful additions | Added files that fail when run at that commit |
| Missed relevant tests | Tests that fail in a full run and that neither the list nor name matching selected. The report uses only the light and full runs each branch already does |
| Agent time and tokens | Measured by the script and its report, from transcripts: the step that runs the command, and any search or test the agent runs to answer it |
| Added test time | The measured time of each added file, on one worker and on four |
| Agent host and branch type | The host from the session. The type is skill text, Python under `wfctl/`, tests only, or repository tooling |

The report gives the median, the 95th percentile, and the total for time and tokens. It lists every branch, and shows the rate with and without the three busiest.

## What it can't show

- **An exact rate.** Runs on one branch resemble each other, so about 30 runs carry the information of fewer independent ones. The error is wider than the 10 to 16 points we estimated for 100 runs. `research.md` in the trial's folder gives the odds of each outcome at 30 runs.
- **How well the lists catch failures.** In 805 past runs, 34 failed, and 23 of those have known tests. 30 runs would have about 1 to 3 failures. The trial lists each one and gives no rate.
- **Other hosts.** Recent work here used Claude Code. Another host gets a rate only with at least 20 runs on 5 branches. The same minimum applies to each branch type.
- **Other repositories, or other weeks.** The result covers this repository in the days it ran.
- **The effect of a reminder.** The real design prints the command when a list is missing. The trial doesn't, so its rate may be low.

## What the result decides

The maintainer sets the bar before the trial starts. We suggest two conditions:

1. The low end of the 90% range for participation is above the rate at which four workers plus the hybrid meet 40% and 20%, recalculated with #1402's measurements and the added test time the trial observed.
2. The hybrid's own saving over four workers is worth its cost. Today's estimate at 80% is 12.5 hours over 24 days, against the cost of building and reviewing it, which is kept in a private repository.

Whatever the result, the instruction and the script are removed when the trial ends.

## Before it starts

1. The maintainer chooses the form of the list. Done on 2026-12-26: a command.
2. The script and its test are written in their own worktree (`949-test-list-trial`), and reviewed.
3. The maintainer approves the PR.
4. The maintainer sets the bar and approves the live start. Merging the instruction starts the trial, so both approvals are needed before the merge.
