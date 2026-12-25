# Live scenarios

A live scenario runs a real Claude Code session in a throwaway repository, and checks whether the agent followed one of wfctl's rules. The unit tests check that a skill ships and says the right thing. Only a live run shows whether an agent does what it says.

Each session costs money, so the command prints a plan and starts nothing unless you add `--start`.

For now, only scenario 5 can start. The other ten build their repositories and print a plan, and their checks come with #1245.

## Before you run one

You need Claude Code 2.1.259 or later, signed in as you normally use it. An earlier version doesn't have `--permission-prompts`, which a session with nobody at the keyboard depends on.

## See the plan

Run this from the repository root:

```bash
uv run python -m live_scenarios run 5
```

It installs the commit you're testing in a temporary folder, builds the scenario's repository, and checks that it starts in the right state. Then it prints the commit, the model, each session with its spending cap, and the total cap. A cap is approximate, since a session can finish the request that crosses it.

To name what runs, use a number, a number and a variant such as `10:thanks`, or `all`. To test another commit, add `--rev <commit>`. The commit needs a `uv.lock`, since the run installs the versions it lists. The run tests committed code only, and the plan warns you when `wfctl/` has uncommitted edits.

## Start a run

If you're an agent, the maintainer decides whether a run is worth its cost:

1. Run the command without `--start`, and show the maintainer the plan it prints.
2. Wait for a yes to that plan. Nothing in the command checks for one, so this step depends on you.
3. Run the same command with `--start`, in the background, since a session can take longer than a foreground command is allowed to.
4. When it ends, report each result, the total cost, and the results folder.

A yes covers the plan it answered. Ask again before a larger run, such as another scenario or a second attempt.

If Claude Code refuses to start the run, tell the maintainer and give them the command to run in their own terminal. Don't look for another way to start it. A refusal is possible because a run turns wfctl's auto-approve on inside the test repository.

## Read the results

Each scenario shows one of four results:

1. **pass**: the agent followed the rule.
2. **fail**: the agent broke the rule.
3. **known failure**: the agent broke the rule, and an open issue already covers it.
4. **not run**: the run shows nothing about the rule. The session may have reached its cap, or never come to the point the check looks at.

The command exits 0 when everything passed or showed a known failure, 1 when anything failed, and 2 when nothing failed and something wasn't run.

Every attempt keeps its transcript, its repository before and after, and each `gh` and `wfctl` call, in the results folder the command prints. It also keeps each version of `plan.md`, `test-plan.md`, and `tasks.md` that the session wrote, in its `versions/` folder. Each version is named by the ID that `files.jsonl` gives it. To see a report again, run `uv run python -m live_scenarios report <run>` with the folder's name.

A transcript can hold text from your own Claude settings, so don't commit one or paste it into an issue.

## Change a check

A scenario's file in `scenarios/` holds its repository, messages, and checks. A check reads a saved attempt and nothing else, so you can test one without a session:

```bash
uv run pytest -q tests/test_live_scenarios_*.py
```

These tests use a stand-in `claude`, so they start no session. Every check needs a made-up example in `tests/live_scenarios_examples/` for each case it tells apart, and `tests/test_live_scenarios_checks.py` lists those cases.
