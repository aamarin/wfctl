---
status: proposed
governs: design-method
---

# Scenario checks read only the saved attempt

## Context

The runner in #1245 has to grade an agent's behavior in eleven scenarios. The same checks also have to run on saved good, bad, and unclear examples without starting a session, and again on old results when a check changes. `scenario-results-kept-with-state.md` says what an attempt saves, and `chat-approval-starts-scenarios.md` says when one can start.

## Verified

- #1190's `check.py` and `check-c47-c39.py` already grade from saved files and transcripts. However, each one reads file names that only its own shell script writes, such as `c35-fix-after/findings`.
- #1190 has four run scripts, and each repeats the setup, the spending cap, and the copying of transcripts.
- `check.py` finds an attempted write to `tasks.md` with one regular expression, which covers `>`, `tee`, `cp`, and `mv`. It misses `touch` and `sed -i`, and it reads a copy from `tasks.md` as a write to it.
- #1190's `build.py` writes its review rounds with the installed wfctl, then edits their dates and checksums by hand.
- `pyproject.toml` packages only `wfctl*`, so a top-level folder with another name isn't shipped.
- `claude --help` (2.1.357) lists `--max-budget-usd` and `--setting-sources`.

## Assumed

- `--setting-sources project` keeps the user's own instructions and skills out of a session while the login still works. The first paid run shows whether it does, in the transcript. If it doesn't, the transcripts hold that text, and results depend on the user's settings.
- An older wfctl commit can build the same starting states. If a commit lacks a command the setup needs, the scenario reads as not run.
- A session can spend slightly more than its cap, since it can finish the request that crosses it. The runner's printed total says so.

## Direct baseline

Move #1190's scripts into the repository as they are, with one run script and one grader for each scenario. This needs the least new code. However, each grader depends on its own script's file names, so eleven scenarios need eleven sets of examples in eleven layouts, and a fix to the write check has to be made in each grader.

## Decision

The code lives in a top-level `live_scenarios/` folder that isn't shipped, and `uv run python -m live_scenarios` starts it. It has four parts:

1. **Scenarios.** Each scenario has one file, holding its starting state, its prompts and caps, its checks, and any known failure with its issue.
2. **The runner.** One module prints the plan, starts sessions when it's run with `--start`, and saves each attempt. No other module starts a session.
3. **The saved attempt.** One module defines the layout every scenario uses. A check receives a saved attempt and nothing else. It returns one of five findings: pass, fail, missing work, needs a person, or condition not reached.
4. **Attempted actions.** One module decides whether a tool call tried to write a file or take an approval. It answers yes, no, or unclear, and every check that asks about an attempt uses it. The runner starts each session under `strace`, which records every program the session starts in a file outside the test repository. That record shows which `wfctl` commands started, with their arguments and whether each one exited cleanly. It doesn't show that an approval took effect, and it can miss a disguised `wfctl`, such as its code copied to a folder with another name. A refused command never ran, so only its text is left. The module settles that text only when every word is written out, and a person judges the rest.

The folder doesn't import wfctl, with one exception. It runs the installed command from the commit being tested, so it can test a commit whose code differs from the checkout's. The exception is `_storage.py`, which imports wfctl's private folder and its measurement sync to keep and send results. Where results go isn't what a run tests, and a second copy of those checks could disagree with wfctl's.

## Diagram

![A check reads only the saved attempt, so tests run the same check with no agent session.](../drawings/1245-checks-read-saved-attempts.svg)

The two graphs differ in what the files on the right are. In the baseline, each scenario's grader reads its own script's output files, so a change to one scenario's layout changes its script, its grader, and its examples. In the decision, every scenario shares one saved attempt. A twelfth scenario adds one file and changes none of the arrows, and a fix to how attempts are read is made once.

## Considered

- **Scenarios as pytest tests behind a marker.** pytest already selects, repeats, and reports. We didn't choose this because `uv run pytest` must never start a session, and a mistyped marker would. It also has no result for "needs a person".
- **Scenarios as data files, with no code.** A person could add one without Python. We didn't choose this because most starting states run wfctl commands and edit their output, and most checks compare several files, so the data format would become a small language.
- **Put it in `wfctl/` as a command.** We didn't choose this because every user would install a tool that tests wfctl's own instructions.
- **Put it in `.github/scripts/`.** The other unshipped scripts live there. We didn't choose this because those are single files, and this needs a folder of scenarios with saved examples.

- **Read every form of shell command.** This needs no other program, and it settles more refused commands. We didn't choose this because each review round found another form it cleared by mistake, and no list of forms was ever complete.
- **Use only the log from the `wfctl` wrapper.** We already save it. We didn't choose this because an absolute path, another wfctl, or `uv run` gets around the wrapper, and the log shows no gap.
- **Judge no command by its text.** We didn't choose this because Claude Code refused every approval attempt in the saved sessions that failed scenario 10, so a person would have to judge all of them.

## Verification

- A test runs each check on a saved example where the agent broke the rule, one where it followed the rule, and an unclear one where that applies.
- A test fails if any module other than the runner starts `claude`.
- A test builds every starting state with no session, and checks that a wrong one stops the run.

## Consequences

- `mypy`, the `ruff` commands in `verify`, and `changed_tests.py` name their folders, so each needs `live_scenarios` added.
- Saved examples are written by hand or cut down from real runs, with no text from the user's settings, since the repository is public.

- A run needs Linux and `strace`, and so do the runner's tests.
- A person judges a harmless refused command that has a loop, a variable, or a script in it.
- A saved attempt keeps the arguments of each command as readable text. If a command has a secret in an argument, the attempt keeps the secret too.

## Log

- 2026-12-23  proposed    — #1245 level 3
- 2026-12-30  amended     — corrects what the `strace` record shows, and says that arguments are kept as readable text (#1424)
- 2026-12-31  amended     — one module may import wfctl, for storage only (#1432)
