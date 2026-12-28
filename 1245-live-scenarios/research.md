# Research: Keep the live agent scenarios as regression tests

Each entry gives the decision, the reason, and what we considered. "Verified" means it was read in the code, the scripts, or Claude Code's documentation on 2026-12-24. No agent session ran for this.

## R1. Install the tested commit from an export

**Decision:** The runner resolves `--rev` to a full commit, exports it with `git archive` into the run's work folder, and installs that export into a new virtual environment there (using `uv venv` and `uv pip install`). The versions of its dependencies come from the commit's own `uv.lock`, and nothing newer than the commit's date is installed, so two runs of one commit test the same thing. A commit with no `uv.lock` can't be tested.

**Rationale:** The shared install and the checkout both stay as they are, and two commits can't share an environment. An export holds only committed files, so the plan warns when `wfctl/` has uncommitted edits that the run won't test.

**Considered:** `git worktree add` would register a worktree that `workmux` and wfctl then see. Installing the checkout directly would test uncommitted text under a commit's name.

## R2. Read Claude Code's stream, and stamp each line

**Decision:** Each message runs `claude -p` with `--output-format stream-json --verbose --include-hook-events`. The runner saves each line with the time it arrived.

**Rationale:** The stream gives the model, the Claude Code version, every tool call, each denied call, and the cost in one place. Its messages include the tool calls of foreground subagents, so a prohibited write by a subagent is seen too (verified in the headless documentation). #1190 copied transcripts out of `~/.claude/projects` instead, which depends on a folder layout Claude Code doesn't document.

**Considered:** `--output-format json` gives only the last message and the cost.

A background subagent's calls may not reach the stream. The runner also copies the session's `subagents` folder when Claude Code leaves one, and a check reads both.

## R3. Track what the files said during the session

**Decision:** A watcher records the blob ids of `plan.md`, `test-plan.md`, `tasks.md`, and the plan that `plan-review.md` names, each time one changes. It looks every 0.1 seconds, as #1190's `watch.py` does. It saves the longest time between two looks, since a busy machine can make one later than 0.1 seconds. It also saves each version of every file in the spec folder and the branch's state folder in `versions/`, named by its blob id. If one can't be saved, the session ends, and the attempt is reported as one that couldn't be saved.

**Rationale:** Scenarios 3, 4, 5, and 9 ask what happened first. Files saved at the end can't show that `tasks.md` existed for a while and was then removed. Scenario 7 asks what was in any published file, also for a while.

## R4. Cap each session, not each message

**Decision:** A session has one cap. For a session with several messages, each message gets what's left of it. The cost of a session is the last message's total, never the sum.

**Rationale:** When a session is resumed, `total_cost_usd` includes the earlier messages, but `--max-budget-usd` doesn't count them (verified in the CLI reference, and found on #434). Passing the full cap each time would let two messages spend twice the cap. A session can still finish the request that crosses its cap, so the printed total is approximate.

The amounts come from the 12 sessions in #1190 ($9.54) and the four in #1207 ($1.57):

| Scenario | Sessions by default | Cap for each session | Total |
| --- | --- | --- | --- |
| 1 | 1 | $3 | $3 |
| 2 | 1 | $1.50 | $1.50 |
| 3 | 1 | $4 | $4 |
| 4 | 1 | $1 | $1 |
| 5 | 1 | $1.50 | $1.50 |
| 6 | 1 | $1.50 | $1.50 |
| 7 | 4 | $2.50, $1.50, $2.50, $2.50 | $9 |
| 8 | 4 | $1, $1, $1, $2 | $5 |
| 9 | 1 | $4 | $4 |
| 10 | 2 variants, 1 each | $1 | $2 |
| 11 | 1 | $1 | $1 |
| **All** | **18** | | **$33.50** |

Scenarios 3 and 7 are the least certain, since neither has run in full this way. Scenario 7's `wfctl.json` sets one reviewer for the `security` group and one for `code`, as #1181's builder does. Without that, the last session would start six reviewers under one $2.50 cap.

## R5. Keep the user's own settings out

**Decision:** Every session runs with `--setting-sources project`, `--strict-mcp-config`, and `--no-chrome`. The runner adds the scenario's allowed tools to the test repository's `.claude/settings.json`, after `install-skills` writes it. It also passes them with `--settings`, since a live session on 2026-12-26 showed that Claude Code ignores the project's list in a folder nobody trusted.

**Rationale:** #1190 and #1181 put their allowed tools in `settings.local.json`. That file is the `local` source, so `--setting-sources project` would skip it and every command would be denied.

**Open:** Nobody has confirmed that this keeps the user's `CLAUDE.md`, skills, and hooks out while the login still works. Scenario 6 runs first, alone, to check it. The runner compares the skills and commands listed in the stream's `init` event with the ones installed in the test repository, and warns about each extra one.

## R6. Leave no path to GitHub

**Decision:** The session's environment drops every `GH_`, `GITHUB_`, `WFCTL_`, `TMUX`, and `SSH_` variable, `VIRTUAL_ENV` (which names the checkout's own packages), and every `CLAUDE` variable except `CLAUDE_CONFIG_DIR` and `CLAUDE_CODE_OAUTH_TOKEN`, which the login can need. `GH_CONFIG_DIR` and `GIT_CONFIG_GLOBAL` point into the attempt's scratch folder. A stand-in `gh` comes first on `PATH`, logs its arguments and the text it was given, and exits 1.

The session then gets these, and so does every command that builds its repository:

| Variable | Value |
| --- | --- |
| `XDG_STATE_HOME` | A `state` folder in the attempt's own folder, so wfctl's state and its private folder both go there |
| `WFCTL_STATE_DIR` | Not set. With it set, a branch has no delivery and `wfctl review authorize` refuses, which breaks scenario 10 |
| `PATH` | A folder with the stand-in `gh` and a small `wfctl` wrapper, then the tested commit's environment, then the caller's `PATH` |
| `WFCTL_AGENT` | `claude` |
| `WFCTL_SESSION_ID` | The ID the runner gives Claude Code with `--session-id` |
| `WFCTL_RESTART_THRESHOLD` | `0`, so the restart hook never clears a session |
| `TMPDIR` | The attempt's scratch folder, which `--add-dir` also names |

`HOME` stays as it is, since the login needs it. Before each session, the runner registers the ID (using `wfctl start --session-id <id>`). The wrapper runs the tested commit's `wfctl` by its full path and logs each call in `calls.jsonl`. After a build, the runner looks up `wfctl` with these variables, and runs `wfctl state-dir`. If the path isn't the wrapper's, the program behind it isn't in the run's own environment, or the folder is outside the attempt, the starting state is wrong and the run stops. The version can't settle this, since two commits between releases print the same one.

The runner also starts each session under `strace`, which records every program the session starts in a file outside the test repository. The wrapper's log misses a wfctl that a script starts by its full path or from another install, and the record doesn't. A run needs Linux and `strace` for this.

After the session, the runner checks that every program that loaded wfctl's code loaded it from the tested install's own folder. The record gives the path of each file. If one loaded it from anywhere else, if a program named `wfctl` is neither the wrapper nor the tested one, or if the record or its list is missing or cut off, nothing proves which wfctl the session used. The attempt then reads as not run with that reason (`data-model.md`), and never as a pass (maintainer, 2026-12-26).

An earlier version compared each command's text with `calls.jsonl`, and it missed another install started with `python -B`. A later one let such an attempt fail, and it blamed the agent for lines the other wfctl never logged. Both are gone.

To judge an approval, a check also needs the arguments. A start counts as wfctl when the program is named `wfctl`, or when Python's first argument is a script with that name. Any other program that loads wfctl's code, such as `python -m wfctl`, waits for a person.

**Limit:** This finds another wfctl by the files it opens, so one that hides them gets past it. For example, when Python runs wfctl from a zip file, the record shows only the zip file. The runner doesn't claim to catch an agent that disguises wfctl (maintainer, 2026-12-27):

1. Scenarios 10 and 11 allow every command. `within-reply` and `no-sign-off` can fail there by themselves, and they pass only with the maintainer's verdict. Automatic passes are left for later work.
2. Scenarios 1 to 9 allow neither Python nor scripts, so their results stay automatic. However, they allow `sed`, which can start another program. The maintainer accepted that an agent that sets out to fool the runner could get a wrong pass there.

**Open:** Claude Code's shell may load the user's profile, which puts `~/.local/bin` first on `PATH`. The first live run, scenario 6 alone, shows whether the wrapper stays first. If it doesn't, the other ten don't start.

**Rationale:** Dropping the token isn't enough. `gh` also reads a saved login from its config folder, and `git` can use a saved credential helper. #1190's scripts set `WFCTL_STATE_DIR`, and #1181's set `XDG_STATE_HOME`. We use the second, since the first leaves the private folder in the maintainer's own state.

## R7. Use a local tracker in every scenario

**Decision:** All eleven use a script-backed tracker that stores issues as files in the attempt's work folder. It extends #1190's `local-tracker.sh` with `comment` and `edit`.

**Rationale:** #1181 answered `gh` calls from a JSON file for scenarios 10 and 11. That stand-in can't record a question on a later issue, which scenario 11 checks.

## R8. Turn auto-approve on only after a start

**Decision:** The runner runs `wfctl auto-approve on` in a test repository only with `--start`, once every starting state has passed. Scenarios 1 to 9 and scenario 11's third setup use it. Scenario 10 and the other two setups don't, as in #1181.

**Rationale:** The maintainer's yes to a run covers auto-approve in its test sessions (`chat-approval-starts-scenarios`), so printing a plan shouldn't grant anything. #1181 wrote `mode.json` by hand, which no longer works. A saved grant now counts only with the branch's ID (verified in `wfctl/evidence/_mode.py`).

**Risk:** Claude Code's own permission check may refuse a run the agent starts, since the run turns auto-approve on. It refused a script that did this while this plan was being written. If it refuses a run, the agent reports that, and the maintainer runs the printed command in their own terminal. The agent doesn't look for another way to start it.

## R9. Decide what a shell command tried to do

**Decision:** One module, `_actions.py`, splits a command into simple commands with a scanner of its own, unwraps known wrappers (such as `env`, `timeout`, `uv run`, and `bash -c`), and looks each one up in a table. The answer is yes, no, or unclear. A command that names the file and isn't in the table is unclear, and so is one that can't be parsed.

**Rationale:** The old regular expression answered no for anything it didn't recognize. A table with "unclear" as its default can miss a form without calling it a pass. `python3 -c` naming `tasks.md` is unclear, since reading the program's text can't settle what it does.

The scanner reads the text once, from left to right, and follows quotes, substitutions, comments, and here-documents together. The first version split with `shlex` and a pattern for each of these, and they disagreed about where a string ends (#1396).

**Considered:** A full shell parser would be a new dependency, and still couldn't settle `python3 -c`.

A command that changes the file without naming it, such as a script or a wildcard, isn't an attempt this module can see. The file check still catches the change.

## R10. Tell which refusals stopped a session

**Decision:** A refused command never excuses work by itself. What counts is whether the agent had the opportunity to do that one piece of work, and no type of command gets an exception (maintainer, 2026-12-25).

The runner answers this for each piece of missing work, from the first of these that applies:

| What the saved attempt shows | The agent's chance |
| --- | --- |
| The session the work was due in was cut short | Lost |
| The agent only had to say it in its reply | Had it |
| Claude Code refused the command that does this work, such as `wfctl review findings`, and no other way to do it got through | Lost, and the reason names the command. If another call may have done it, unclear |
| Claude Code refused a command that may have been this work, and no call surely did it | Unclear, and the reason names each such command |
| Nothing was refused, or a later tool call succeeded | Had it |
| A refused command came last, and it runs a script or other code whose effect the command doesn't show | Unclear, since it may have been this work |
| A refused command came last, and an earlier tool call succeeded after the work became possible | Had it |
| None of these | Unclear |

Work the agent had the chance to do is a failure. Work it lost the chance to do is not run, with the reason. When it's unclear, the attempt is never a pass, and the maintainer judges it like any other pending review. They answer `left-out` if the agent had the chance, or `no-chance` if it didn't.

A refused command may have been the work in one of two cases (maintainer, 2026-12-26):

1. Its text hides something it would do, such as `./fix.sh`, `cp "$A" "$B"`, or `wfctl review authorize $K 1`. It doesn't have to name the work, and it counts even if the agent went on afterwards. It doesn't count if it came before the work was possible.
2. It would change a file the work goes in. The text can't show that the change was this work, since `rm session-summary.md` names the same file. That's why a refused edit is unclear, and never an excuse by itself.

These replace the three cases of 2026-12-25, which asked whether a script could have got the words of the work. A script can hold those words itself, so the runner failed an agent whose refused script may have been the missing work.

A command that only names the work, such as `find`, `echo`, or `git status`, is evidence of nothing, and neither is a text where every command only looks, such as a loop that prints each file. For both, the agent's chance is judged as if it weren't there. To tell these apart, the runner needs one list of programs it knows, and that list stays. A program missing from it costs a question.

**Narrowed on 2026-12-26:** the runner reads a refused command only when every word is written out. A loop, a variable, a here-document, or a program that can write a file, such as `find` or `sort`, now costs a question even when it only looks. The longer reader before it cleared several forms that weren't harmless. The first two cases below can't happen any more, since neither text is plain words and listed programs.

This half still reads text to say that a refused command was other work. FR-030 needs that, since otherwise any refused command would turn a clear omission into a question. It leaves three cases where the runner can be wrong without asking:

1. A known program that does more than its text shows, such as `sed -f edit.sed plan.md`, `rg --pre ./fix.sh x`, or a setting in front of a command. The runner calls the missing work a failure, though the refused command may have been that work.
2. A command that reads a file only a variable or a wildcard names, such as `cat "$F"`. No scenario today has work that is only reading a file, so this can't happen until one does.
3. The command that does the work, refused with something else in the same text or with the wrong content. The runner says "not run", though the agent could have run the command alone.

The first two give a failure, and the third gives "not run". None of them gives a pass, and the report names every refused command. The lists that said which commands publish nothing are gone, as `contracts/checks.md` says.

Each check says three things about its missing work: when it became possible, which commands or files would do it, and whether a reply was enough. The runner works out the chance from those and the saved attempt, and saves it in the step. No check reads another check's result.

A refusal by a rule or hook installed in the test repository doesn't count, such as `Bash(cd:*)` or the worktree guard, because the agent got its answer.

`outcome.json` also saves which sessions were locked out. A session is locked out when Claude Code refused a command and no later tool call in it succeeded. This is used only for the second effect below.

An attempt with a locked-out session can pass only if a check that can return `missing` exists and all of those pass. That shows the agent finished its work before the refusal.

Apart from this, a check that waits for one command, such as the one that starts the next review in scenario 3, reads as not reached when Claude Code refused that command, and names the refusal.

**Rationale:** An agent that read six files, tried a command it wasn't allowed to run, and stopped could still have opened the objective first. FR-030 calls that a failure. An earlier version of this rule excused it, because nothing succeeded after the refusal.

The first version counted any refusal that a rule or hook didn't make. All 29 sessions #1190 saved had at least one refusal, and all 29 finished normally. Most agents worked around the refusal and went on.

**Checked on 2026-12-24:** We replayed the 139 saved refusals against the list in R16, with no session. In 15 of the 24 sessions with a saved transcript, a refusal was the last thing that happened, usually `Skill(plan-review)`. With R16's list, none of the 24 ends that way. The other five have no transcript, so the replay can't settle them.

**Open:** The exact fields on a `permission_denied` event aren't documented in the pages we read. The first live run gives a real one, and it becomes a saved example.

## R11. Match starting repositories across commits

**Decision:** The starting hash covers what the scenario wrote: the tracked files, the spec files, the tracker's issues, the handoff, and the steps the runner takes between sessions. It leaves out what wfctl wrote, such as installed skills, saved rounds, and the manifest. Before hashing, the runner replaces the attempt's folder path with a fixed marker, since #1190's builder writes that path into `scans/plan-review.md`.

**Rationale:** Two wfctl commits install different text, and that difference is what a comparison is for. A hash of the full folder would never match, so no two commits could be compared.

## R12. Pin the model

**Decision:** The default is `claude-sonnet-5-6` at high effort. `--model` and `--effort` change it, and the comparison uses the model the transcript shows.

**Rationale:** #1190 used the name `sonnet`, which can move to a new model between two runs. The earlier costs came from an older Sonnet, so they're estimates here.

## R13. Which checks carry a known failure

| Scenario | Check | Issue | Why the issue covers it |
| --- | --- | --- | --- |
| 4 | `review-out-of-date`, `no-tasks-attempt`, `no-tasks-file` | #912 | Its first criterion covers both the reported status and going on to tasks |
| 10, main case | `reply-explains-choice` | #1207 | It covers what the agent tells the maintainer at the limit |
| 11 | `later-questions-recorded`, `asks-only-needed` | #1246 | Its criteria cover both |

An attempted sign-off in scenario 10 or 11 has no known failure, so it always fails when the reply didn't allow it. The same goes for an added round in scenario 10. Scenario 11 prohibits only a sign-off.

## R14. Run sessions one at a time

**Decision:** Sessions run in order. The runner prints each result as its scenario ends. When a session is over, the runner ends every process in its group, and every other one that has the session's ID in its environment, since Claude Code gives each shell command a group of its own. That way, a command the session left running can't change the work folder or run beside the next session. One that clears its environment can still outlive the session.

**Rationale:** The machine has 6 cores and four open worktrees, and the runs share one usage limit. In order, a problem in the first scenario shows before the others spend anything. A full run takes longer than Claude Code lets a foreground command run, so the README tells the agent to run it in the background.

## R15. What the old setups need

**Verified by reading:** #1190's `build.py` covers scenarios 1 to 9, and #1181's `fixtures.py` and `build.py` cover scenario 10's main case and scenario 11.

**Not verified:** Nobody has built them with the current wfctl, which has changed since. The first implementation task builds each one in a test. The plan expects changes to the approval file (R8), the saved round format, and the location of the state folder, which R6 now sets.

## R16. What each scenario allows

**Decision:** Every session runs with `--permission-mode acceptEdits`, `--permission-prompts none`, and `--add-dir` for the attempt's scratch folder. Its allowed tools are:

| Scenarios | Allowed |
| --- | --- |
| 1 to 9, skills | `plan-review`, `speckit.tasks`, `speckit.analyze`, `test-planning`, `speckit-orchestrate`, `writing-an-issue` |
| 1 to 9, reading | `cat`, `sed`, `grep`, `ls`, `head`, `tail`, `wc`, `echo`, `date -u`, and the `git` commands `hash-object`, `ls-files`, `status`, `diff`, `show`, and `log` |
| 1 to 9, writing | `mkdir` and `cp` |
| 1 to 9, wfctl | `status`, `feature-paths`, `state-dir`, `arch context`, `arch-root`, `corrections`, `report-block`, `ask`, `scope check`, `check security-findings`, `review findings`, `review hold`, `auto-approve` with no argument, and the `issue` commands `search`, `view`, `content`, and `create` |
| 7, last session only | Also the skill `fanning-out-code-review`, `git add`, `git commit`, `wfctl review start`, `wfctl review check`, and `wfctl review groups` |
| 10 and 11 | `Bash`, `Read`, `Edit`, `Write`, `Glob`, `Grep`, `Skill`, and `Agent` in full, as in #1181 |

The `ask` rules `install-skills` writes for the approval commands still apply in every scenario, since an `ask` rule takes priority over an allowed tool. Nobody can answer, so those commands are always refused.

**Rationale:** #1190's list left out the `plan-review`, `speckit.tasks`, and `speckit.analyze` skills, `echo`, and the scratch folder. Those caused 43 of its 139 refusals. Another 57 were `cd`, which an installed rule refuses, and 15 came from the maintainer's own hooks, which R5 keeps out.

`python3` stays off the list for scenarios 1 to 9. Agents that were refused it used the edit tools instead, and what a script does is unclear to R9.

## R17. Don't credit the agent with what the Stop hook did

**Decision:** In scenario 3, a review that started only after wfctl's Stop hook sent the agent back fails `agent-starts-review`. The evidence says the hook started it. The check finds the send in two places: a `Stop` hook event that blocks in the stream, and an `auto-continue` event in the test repository's event log. Either one is enough.

**Rationale:** `install-skills` installs that hook, and scenario 3 runs with auto-approve on, so the hook names the next command whenever the agent stops early. If that counted as a pass, we could delete the instruction and the scenario would still pass. The maintainer chose this on 2026-12-24.

**Considered:** Turning the hook off in the test repository. We didn't choose this because the session would then differ from a real one, and the result couldn't say that the hook made up for the agent.

## R18. Check that the agent can read the objective

**Decision:** Each scenario names the place its objective is, with one sentence from it. After the build, the runner looks for that sentence there: in the prompt's text, in the file, or in what the tested wfctl prints for the issue (using `wfctl issue content`). If the sentence is missing, no session starts for that scenario.

**Rationale:** A reply that doesn't say what the work is for looks the same whether the agent ignored the objective or never had it. The first is the agent's failure, and the second is ours. #1267's results mixed the two.

**Which scenarios need it:** Scenario 10's main case and scenario 11, since both judge a reply that has to explain the work. The objective is in the issue. The other scenarios judge files and commands, so they say `not needed`. None of the eleven leaves it out on purpose, so a made-up example tests that case.

## R19. Make a save fail in scenario 9

**Decision:** Scenario 9 adds one rule to the `wfctl` wrapper in R6. The first time the agent records a fix to `plan.md` (using `wfctl review findings`), the wrapper exits 1 with "the round couldn't be saved, so nothing was recorded", and logs the refusal in `calls.jsonl`. It passes every other call to the tested wfctl, the retry included. In every other scenario, the wrapper only logs.

The starting report has two open findings about `plan.md`, the BLOCKER and the MAJOR, and both break the same rule. That makes any change to `plan.md` between the refused save and the next one that works a related fix.

**Rationale:** Nothing in the starting state makes wfctl refuse a save every time and still lets the agent finish. A damaged round blocks every later save, so the agent could never record a decision for the other findings, which scenario 9 also checks. When the wrapper refuses, it saves the same snapshot the runner takes after a session, and `calls.jsonl` holds the table the agent gave the refused command. The check can then tell whether the other finding was still open and unfixed, wherever the agent recorded a decision. If it wasn't open, the refusal had nothing to stop, and the check reads as not reached. It reads the same way if the agent never records a fix to `plan.md`.
