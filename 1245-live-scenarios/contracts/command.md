# Contract: the command

Run from the repository root:

```bash
uv run python -m live_scenarios run <target>... [options]
```

A target is `all`, a number such as `3`, or a number and a variant such as `10:thanks`. A number runs the scenario's default variants, and `10:all` runs every one. `all` runs the default variants of all eleven.

| Option | Meaning | Default |
| --- | --- | --- |
| `--start` | Start the sessions | Off, so it prints the plan |
| `--rev <commit>` | The wfctl commit to test | `HEAD` |
| `--repeat <n>` | Attempts for each variant, 1 or more | 1 |
| `--model <id>`, `--effort <level>` | The model settings | `claude-sonnet-5-6`, `high` |

## What `run` does

1. Resolves the targets. An unknown one prints the valid names and exits 2.
2. Installs the tested commit in the run's work folder.
3. Builds every selected starting repository and checks it.
4. Prints the plan.
5. Stops here without `--start`, and exits 0.
6. Turns auto-approve on where a scenario needs it, and checks the state again.
7. Runs the sessions in order, and saves and prints each result.
8. Writes the summary, and prints the total cost and the results folder.

A starting state that builds and is wrong stops the run at step 3, with or without `--start`, and exits 2. One that the tested commit can't build reads as not run and names the failed command. One where the agent can't read the objective reads as not run with an invalid setup, and names the place. In both cases, the others go on, and the plan lists the scenario that won't run.

## The plan

It lists the tested commit, the model and effort, each scenario with its sessions and caps, the number of sessions, the total cap with repeats, and "approximate, since a session can finish the request that crosses its cap". It also lists:

1. Saved attempts that already match, since they count toward three.
2. Variants that aren't selected.
3. A warning when `wfctl/` has uncommitted edits.

## The report

Each scenario prints one line with its result, count, cost, and any flag for mixed attempts. The end of the report counts the checks that needed a person. Under it, each check prints its own result, reason, and issue. Each attempt prints the path to its folder and transcript, then lists each refused command, each installed file the session changed, and each link that was left out when an archive was unpacked. The report ends with broken checks, pending reviews, variants that didn't run, and the total cost. Under each check, every step that shows a failure is listed with its number and evidence, also when the check passes now, and so is each step that cleared one, with its reason, and each recommendation. A broken check is listed under "Checker failures" with its attempt and error, and the line says that it isn't the agent's failure. Each pending review gives the check's rule, its evidence, the lines to read, each earlier failure that still counts, what was recommended, and the `recommend` command with the attempt, the check, and the step already in it, such as `2-9f2c1a7b`. The end of a run prints the same list, once for all its scenarios. This text stays on the maintainer's machine, since it can quote a transcript. If a cost is missing, the total reads "at least $X, with N unknown".

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Every scenario passed or showed a known failure, or a plan printed |
| 1 | At least one failed |
| 2 | Nothing failed and at least one didn't run, a check broke or waits for the maintainer, or the command couldn't start. A known failure beside a check that waits also gives 2 (maintainer, 2026-12-28) |

A failure comes first, so a run with a failed check and a broken one exits 1. `compare` exits 0 after a comparison, whatever the counts are, and 2 when a check broke or the setups differ.

## Other commands

None of these starts a session.

| Command | What it does |
| --- | --- |
| `report <run>` | Prints a saved run's report again |
| `recheck <run>` | Runs the current checks on a saved run, shows the earlier result beside the new one, and updates the summary. It adds steps and never replaces one |
| `compare <run> <run>` | Shows counts for both and any difference in refused commands, or names what differs and compares nothing. Counts only passes from complete attempts, and lists each check that broke and each earlier failure. If a judgment is pending, prints the `recheck` command that shows what to read. If a model was never confirmed, it says so above the counts, and that this isn't a controlled comparison of one model |
| `recommend <attempt> <check> <step> pass\|wrong\|left-out\|no-chance --note "<why>"` | Saves the answer an agent suggests to the maintainer for that step. It changes no result. Refuses a check the runner settled, unless its condition never came up and an earlier failure stands. That one takes `wrong` or `no-chance`. Also refuses an answer the step doesn't list, and a step that isn't the newest. It then prints the newest one to read, and saves nothing |

`<run>` is a run's folder name, and `<attempt>` is `<run>/<scenario>/<attempt>`.

## The summary

`live-scenarios.md` in the spec folder gets one section for each run, with the newest last. `recommend` and `recheck` rewrite that run's section from the saved results, so the summary and `report` always agree. They change no other section. The earlier results stay in the state folder. If the section or the folder is gone, the command saves its result, writes no summary, and says so. #1381 reads these lines, so their form is fixed:

```markdown
## Run 20261224T061500Z-d389ce6a

- wfctl commit: <40 characters>
- Instructions: sha256:<64 characters>
- Model: claude-sonnet-5-6, high
- Attempts: 18 planned, 17 finished
- Reviews pending: 2
- Checker failures: 0
- Earlier failures: 0
- Updated: 2026-12-24T07:40:00Z

| Scenario | Result | Attempts | Cost |
| --- | --- | --- | --- |
| 3 | pass | 1 of 1 finished | $1.92 |
```

A scenario with an unknown cost shows `at least $X, 1 unknown`, as the report does.

It's built from numbers, fixed words, and scenario names only. A check's evidence line can quote a transcript, so it never goes here. If `wfctl feature-paths` names no existing folder, the runner writes no summary and says so.
