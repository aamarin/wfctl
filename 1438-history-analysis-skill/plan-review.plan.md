# Implementation Plan: History analysis skill

**Branch**: `1438-history-analysis-skill` | **Date**: 2026-12-29 | **Spec**: `spec.md`
**Input**: `spec.md`, `design.md`, four records, and #1371's procedure at `ba5eee4a`

This plan builds the reusable analysis skill, on made-up history only. The personalized `SKILL.md` is what a run produces, and #1305 owns the first real one. wfctl's activation of any skill is a separate issue.

This plan authorizes no work. Implementation, the paid runs, and any use of real history each need the maintainer's own approval.

## Summary

A developer runs `analyze`, which stays open for the whole run. It copies and checks the personal projects that nobody else wrote in, leaves out everything from 2023 on, waits for `send`, and starts the agent. The operating system lets the agent open only the prepared material and its own files. The agent reads the material, proposes candidates, and asks questions. When the agent ends, `analyze` shows the result, writes a private report and `SKILL.md` after `save`, and deletes everything else. `discard` deletes a finished run.

Scripts decide what can be sent, whether the evidence is real, and what gets written. The agent only reads and proposes. This split comes from the research, where an agent found the patterns by itself, but also sent a confidential file and saved rules nobody confirmed.

## Technical Context

**Language/Version**: Python 3.11 and 3.13, which CI runs
**Primary Dependencies**: none beyond the standard library. `git` and `bubblewrap` have to be installed on the machine
**Storage**: plain files in `~/.local/share/history-analysis/` (`data-model.md`)
**Testing**: `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/ history_analysis/`, `uv run mypy`, and `uv run wfctl verify`
**Target Platform**: Linux 6.2 or later, in a terminal. The commands refuse to run anywhere else
**Project Type**: command-line tool with an agent skill
**Performance Goals**: none set. The research used 25 and 28 commits, and this version is for one developer's personal projects
**Constraints**: nothing private in the repository, the spec folder, the state folder, or test output. The scripts use no network. Minimal-complexity bias
**Scale/Scope**: two commands, one skill, one made-up example, and one independent validation case

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md`, the accepted records, and the testing policy.

- [x] Validation plan exists: `test-plan.md` names the tests, and `wfctl verify` runs the checks.
- [x] Complexity is justified: there's no new dependency. Each script exists because the research showed an agent failing without it, or because a criterion asks for it.
- [x] Ownership is stated: see the table below.
- [x] A failing test is committed before the code that makes it pass (`testing-policy.md`).
- [x] Nothing installs for every wfctl user (`design/1438-history-analysis-own-folder.md`).
- [x] Private output stays outside anything wfctl pushes (`review-reports-stay-local.md` is the closest precedent).
- [x] Both level-2 records are accepted. The maintainer accepted `history-use-follows-permission` and `developer-approves-saved-guidance` on 2026-12-29. The second one replaces `developer-confirms-run-preferences`.
- [ ] `agent-reads-only-approved-history` replaces the first one, because the protection around the agent changes the threat model. It's proposed, and the maintainer has to accept it before any code.
- [x] The limits of the first version and of #1305's evaluation are kept apart from the skill's lasting rules (see the table in `spec.md`). `_rules.py` applies the first kind, and nothing here enforces the second.

### Who decides what

| Value | Decided by | Why nobody else can |
| --- | --- | --- |
| Which content can be sent | The developer, enforced by `analyze` | The history doesn't record who owns a project's content. The agent would have to read it to judge |
| Who made a choice | The developer | An account name doesn't show who thought of it |
| Whether another person or an AI tool worked on a project | The developer, checked against every account in the copy | An address doesn't say whose it is, and AI help often leaves no trace |
| Whether an old preference still holds | The developer | The history ends in 2022 |
| Whether a choice counts | #1371's rules, through `_rules.py` | A second copy could disagree with the approved one |
| Whether a quote is real | `_finish.py` | The agent wrote the quote |
| What an agent can open | The operating system, set up by `_barrier.py` | An agent told to stay away can still look |
| Whether the material is what was approved | `analyze`, from the fingerprints in the list | The agent runs beside it |
| Whether a rule is a preference | The developer, enforced by `_finish.py` | Neither a pattern nor an agent's explanation shows what they prefer |
| Whether a run's evidence is gone | `_cleanup.py` | The agent's own session is part of what has to go |
| When a personalized skill loads | Outside this issue | wfctl owns the pipeline's steps |

## Project Structure

### Documentation (this feature)

```text
1438-history-analysis-skill/      in the spec store
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── test-plan.md
├── criteria-changes.md
├── criteria-comparison.md
├── contracts/commands.md
├── contracts/validation.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
history_analysis/
├── README.md            the usage guide, the permission checklist, and the limits
├── __init__.py
├── __main__.py          reads the command and runs `analyze` or `discard`
├── _terminal.py         checks for a person and reads the typed word
├── _sources.py          reads sources.toml and says what each permission allows
├── _git.py              reads commits, renames, and contents from Git
├── _exports.py          reads the GitHub and Gerrit JSON files, and the accounts on issues
├── _check.py            checks the copies on this machine, replaces names and secrets, and builds the list
├── _prepare.py          writes exactly what the list describes, and records what was sent
├── _agents.py           each known agent, with its fixed settings, first prompt, and session files
├── _barrier.py          tests bubblewrap and starts the agent inside it
├── _rules.py            the only module that loads #1371's script. It also applies the cutoff and the first version's other limits
├── _store.py            reads and writes the private folder
├── _finish.py           checks candidates, shows the result, and writes it after save
├── _cleanup.py          ends the agent, deletes a run, and finishes after a crash
├── _score.py            scores the independent case
├── skill/SKILL.md       the analysis skill, which holds nobody's preferences
└── example/             made-up Git, GitHub, and Gerrit inputs

tests/
├── test_history_analysis_barrier.py
├── test_history_analysis_prepare.py
├── test_history_analysis_finish.py
├── test_history_analysis_cleanup.py
├── test_history_analysis_rules.py
├── test_history_analysis_score.py
└── test_history_analysis_package.py
```

These existing files change too: `pyproject.toml` (`[tool.mypy]`), `wfctl.json` (`verify` and `verify_light`), and `AGENTS.md`, to list the new folder. `.github/scripts/changed_tests.py` and its test map a file in the new folder to its tests, so that the light run picks them. `.github/workflows/ci.yml` installs bubblewrap for the test jobs.

**Structure Decision**: One top-level folder outside the wheel, as the level-3 record proposes. Test repositories are built by the tests in a temporary folder, so no repository is stored inside this one.

## How each part works

### Before `send`

`analyze` first takes `lock`, a file in the private folder and outside `run/`. If another run holds it, `analyze` refuses and changes nothing. The system releases the lock if the process dies, so a `run/` folder that's there while we hold the lock was left by a crash. Only then does `_cleanup.py` finish that deletion. `analyze` refuses to continue if a finished report or `SKILL.md` is there.

It then checks that it's on Linux, that no program can type into the terminal for the developer, that the private folder can't be shared and only the developer can read it, and that the protection around the agent works.

It refuses an agent that isn't in `_agents.py`, or that hasn't been shown to keep and delete its sessions, except with `--example`. No agent counts as shown until the first approved run on made-up history. The developer picks an agent by name, so its session settings can't be left out.

It reads `sources.toml` and refuses a project that fails any part of FR-006. When the first copy starts, it moves the file into `run/`, so the answers are deleted with the run. It copies each remaining project with a local `git clone --mirror`, which takes every branch, and reads everything after that from the copy. It leaves out a shallow or partial clone, and one whose copy has missing objects. For a project that was on GitHub, it compares the exports with the full list of issue and pull request numbers. A pull request with no export leaves out the project. For a number that's in neither one, it asks the developer, and "not sure" leaves out the project. When a project is left out, its forks and copies are too. `research.md` says what this can't detect.

`_check.py` then lists every account from commits, coauthor lines, issues, pull requests, reviews, and comments. The developer has already listed their own in `mine` and the bots, services, and AI tools in `not_people`. `analyze` asks about any other account. If one is or may be another person's, or the developer isn't sure, it deletes the run. It also lists the folders, file names, license headers, confidentiality notices, and names of AI tools, in every change, including the ones the cutoff leaves out. A sign that AI helped before the cutoff leaves out the project. A sign with no clear date counts as before it.

`_check.py` also makes the text that would be sent. It replaces the names, addresses, and logins from the account list with roles, and the names in `never_write`. It then removes each string that looks like a password or a key, in code, messages, comments, and file names. The list shows where each removed string was. `analyze` asks whose each one is, and deletes the run if it is or may be someone else's. A commit ID on its own is never flagged. `data-model.md` has the replacements, and every later check reads the replaced text.

`_rules.py` leaves out each change dated January 1, 2023 or later, by the latest of its author date, commit date, last edit, and merge. It compares each date by its recorded offset and in UTC, and both have to be before 2023. A missing or doubtful date leaves it out too, and so does a bot. `analyze` prints the counts by project, and the developer types `send` or `finish`. Any other answer, an empty one included, sends nothing and asks again. After `finish`, it deletes the copies and writes a report with the counts and no `SKILL.md`.

If the list has both public and private projects, `analyze` refuses it unless `public_ran_short` is `yes`.

Confidentiality notices and license headers are shown and don't hold back a file, because leaving out part of a project would bring back mixed sources. The developer takes the project off the list or approves it.

### While the agent runs

After `send`, four things happen in this order:

1. `_prepare.py` writes each file in the list, and nothing else. It compares each one with the fingerprint in the list. If one differs, `analyze` deletes the run.
2. It writes `sent.json`, with the project names and change IDs.
3. `_cleanup.py` deletes `copies/`, and the example's own projects if there are any, and checks that they're gone.
4. `_barrier.py` tests the protection again, this time with the original projects, and starts the agent.

**What the agent can open is decided in one place.** `_barrier.py` builds the one bubblewrap command, and both the tests and the agent use it. The agent gets `prepared/` read only, `work/` and `agent/` to write in, an empty temporary folder, the system's programs, and the few extra files its entry lists. It gets a short, fixed set of environment settings and no sockets from the developer's session. If an original project is inside a folder the agent can read, `analyze` refuses.

**The test has to show both sides.** A small program inside the protection reads an approved file, and has to fail on a file in `run/`, a file in the home folder, and, in the second test, each original project. A missing bubblewrap, one that can't start, and an approved file that doesn't open all count as failures.

**The agent ends when `analyze` does.** bubblewrap runs it in its own process space and ends it if `analyze` dies. We haven't tried this yet. It also holds `run/agent.lock` open. If a process still holds that file at the next start, `_cleanup.py` ends that process and no other. No process ID is saved.

**The agent gets the analysis skill in its first prompt.** The prompt names the path of the copied skill and tells the agent to follow it.

While the agent runs, `analyze` checks for `stopped.txt`. Any stop note ends the agent and deletes the run.

`analyze` handles the signals for Ctrl-C, a closed terminal, and a request to end, starting before it makes the first copy. Each one ends the agent, forcibly if needed, and deletes `run/`. During a deletion it ignores all three, and a failed write to a closed terminal doesn't stop it. `sent.json` is deleted last, and then its list is printed. After a crash, the list is printed first. A damaged `sent.json` never stops a deletion.

### The analysis skill

The agent follows five steps: read the changes, ask the developer about each choice, group choices that solved the same kind of problem, look for contrary examples and other explanations, and then write candidates and questions. For each choice, it asks which parts they wrote themselves, whether they shaped it, and whether anything required it. It looks for names, including ordinary variables and functions, how responsibilities are divided, and when a new abstraction was chosen over a simpler version. For each candidate, it asks whether the preference still holds and where it came from. A rule that came from an old framework and still holds is worded without the framework. It asks about a reason only where someone could disagree with it. If it finds content that is or may be private or someone else's, or the developer says a permission ended or asks for evidence to be deleted, it writes `stopped.txt` with one of four words, and `analyze` ends it. If early AI help turns up, it records that for the project in `decisions.json` instead, and the run goes on. If the developer claims only part of a commit, it asks who or what wrote the rest. The instructions stay short, because longer ones made results worse in the research.

### After the agent ends

`_finish.py` treats everything in `work/` as untrusted, and reads it once. A file it can't read, or a field with the wrong type, means that nothing in it counts, and never stops the command.

It first compares the prepared material with the fingerprints in the list. The agent can't change that material, so a difference means the protection failed, and the run is deleted. It then checks every quote against the prepared change, and asks `_rules.py` what each choice counts toward. A `pattern` needs three choices with the script's `coding` result, and a `reasoning` needs three with `judgment`. Anything with fewer is dropped or becomes a question.

It keeps a rule in the report if `still_holds` isn't `yes`, or if `came_from` is missing or `not sure`. It saves a description only if every rule it explains is saved. If a rejected idea comes back from other choices, it shows the earlier rejection. The report has at most ten questions and lists the rest as deferred.

It refuses text for the report or `SKILL.md` that has eight words in a row from the prepared material, or a name in `never_write`. It compares words only, so other line breaks, spacing, punctuation, or capitals don't hide a match. In `SKILL.md`, it also refuses a private project's name, path, or commit ID. The developer can type `back` to have the agent reword it. Eight is our starting point, and the tests check it against the made-up example.

**What's shown is what's saved.** `_finish.py` makes the text of both files once, shows it, and keeps it in memory. After `save`, it writes that text, and doesn't read `work/` again. Any answer but `save` or `back` saves nothing and asks again.

It writes the report to `run/report/` and `SKILL.md` to `run/result/`. The report ends with the names and IDs of what was sent. `_cleanup.py` deletes everything else in `run/` and checks that it's gone. Only then does the report move to `report/`, and `SKILL.md` to `result/` after it. If the power fails before the second move, `run/result/` is still there, so the next start deletes the run and the moved report. Without `run/result/`, the next start deletes only `run/`, since an agent that somebody started by hand can create that folder again.

### `discard`

It tries to take `lock`. If a run is open, it sends that process the request to end, and waits for the lock. The open run deletes its own evidence. `discard` deletes a leftover `run/` only while it holds the lock.

If there's a finished report or `SKILL.md`, it prints the warning in `contracts/commands.md` and waits for the developer to type `discard`. Any other answer, Ctrl-C, or a closed terminal leaves both files as they are. The warning text is one constant, and `analyze` prints it too when it refuses to start (FR-067). Before it deletes the report, it reads the list of what was sent, and shows it afterward. If the report is gone, it says that it can't. It deletes the report last, so an interrupted `discard` can still show the list the next time.

Nothing runs after either command exits.

### Using the result later

Loading the file needs no code. A finished `SKILL.md` is a plain file that names no model and no end date, so any later session can load it by its path. The usage guide says when the developer has to stop using it (FR-065), including when a choice that counted turns out not to be theirs, since nothing is running that could notice.

### Validation

`_score.py` follows `contracts/validation.md`. It's tested on hand-written results, so the scoring is proven before any paid run.

## Order of work

1. **Folder and checks**: the empty package, the lint and type lists, the mapping for the light run, bubblewrap in CI, and the packaging tests.
2. **The lock, cleanup, and signals**, so that every later step already deletes what it makes.
3. **The protection around the agent**, with a stand-in agent. It comes before anything that reads a project.
4. **The source list, the copy, and the check**, with every test for content staying behind. None of it needs #1371.
5. **`_rules.py`**, with #1371's examples. It waits for #1371's branch to merge, since the script isn't on `main` yet. Until then, its tests use a stand-in that refuses everything, so nothing can pass by accident.
6. **The last step**: the evidence checks, the report, and `SKILL.md`.
7. **The analysis skill, the example, and the usage guide.** The example has an old framework that required some choices, a preference from the same code that still holds, a project with one comment from another person, made-up keys in three places, a private file that has to stay out of reach, and changes on both sides of the cutoff.
8. **Scoring**, on hand-written results.
9. **Stop here for the maintainer's approval of the paid runs.** Then the first run in `contracts/validation.md`.
10. **Stop again after the first run.** If it passed, a reviewed commit records the evidence in the agent's entry. Only then can the other eight runs start, in the order given there.
11. **Release**, once #1371's examples pass here. If #1371's text changes after `ba5eee4a`, compare it with this plan and the architecture records first. A material change to one of them goes back to the maintainer for acceptance.

Tests that need bubblewrap are skipped on a machine without it, with a message that names what wasn't shown. CI installs it, and fails if any of them is skipped. This means that a missing bubblewrap never reads as a passing test.

Step 8 can run in parallel with the others.

## Following #1371's procedure

The maintainer approved #1371's procedure at `ba5eee4a` on 2026-12-29, for the first evaluation. This plan follows its steps 1 to 8. The approval gives no access to real history, and it doesn't cover the privacy decision or the check on the agent's sessions.

Merging code that uses the script waits for #1371's branch to reach `main`. Nothing else waits for #1371.

This is how `_rules.py` fills in the script's labels:

| Label | Where it comes from |
| --- | --- |
| `Source.kind` | Always `project`, since transcripts and earlier runs are refused |
| `Source.owner` | `owner` and `client_material` in `sources.toml` |
| `Source.others` | `others_wrote`, checked against every account in the copy |
| `Source.permission` | `granted` only if access, model analysis, and storage are all granted |
| `Source.copied` | `complete` only if the clone has all of its history, every listed pull request and the issue list was copied, and each missing number is explained |
| `Source.ai_help` | `ai_before_2023`, changed to `helped` if the check finds a sign, or if `ai_helped` is recorded for the project during the run |
| `Change.dated` | The latest date on any part of the change, compared with January 1, 2023 |
| `Change.agent` | `not_people`, any sign of a bot or an AI tool, and the developer's answer |
| `Record.answer` | `wrote` in `decisions.json`, for that piece |
| `Record.kind`, `Record.disputed`, `Record.shows_choice` | The same fields of the piece in `choices.json`. `shows_choice` is also `no` if the quote isn't real |
| `Choice.contributions` | `shaped` in `decisions.json`. `followed` becomes `accepted_only` |
| `Choice.shaping_conflict`, `Choice.alternative`, `Choice.independent` | The same fields in `choices.json` |
| `Choice.constraint` | `constraint` in `choices.json` with `required_by` in `decisions.json`. A sign the developer hasn't explained is `unknown` |
| The reason given to `discard` | The word in `stopped.txt`, what `analyze` found, or what the developer picked. "No longer needed" isn't a loss, so it's never passed to the script |

`data-model.md` says what a missing field becomes. It's always the value that stops the choice from counting.

The script doesn't cover the threshold of three or what `SKILL.md` may contain. `_rules.py` applies the first, and `_finish.py` checks the second. It doesn't cover the limit on runs either, and neither do we, since that limit belongs to #1305's evaluation.

## Open for the maintainer

1. **E5: accept `agent-reads-only-approved-history.md` with its threat model.** It replaces the accepted permissions record. Until then, the accepted one stays in force and no code is written.
2. **E2: the bar in SC-005 and SC-006.** It's our proposal, and it's decided with the approval to start the paid runs. Until then, nothing is called a pass.
3. **E4: what happens if an actual agent's sessions can't be kept in `run/agent/`.** There's nothing to decide unless the first run shows that. Until then, `analyze` refuses real projects.

The nine-run plan (E1) is approved, and starting the runs isn't.

## Risks

| Risk | What we do about it |
| --- | --- |
| #1371 changes its rules after we build, or a later version widens them | One module uses them, and its tests run their examples |
| A limit of the first evaluation becomes permanent by accident | `spec.md` lists the three kinds of rule, and a test checks that nothing limits the number of runs |
| An old habit becomes a rule for new code | The developer says whether it still holds and where it came from, and the rule leaves out the old tool |
| The developer forgets that AI helped before 2023 | The check looks for the names of AI tools in every change. It can miss other words (T6), and `discard` covers what comes up later |
| The agent's sessions land outside the private folder, so they can't be deleted | Nobody has tested it. `analyze` refuses real projects until the first approved run on made-up history shows that they stay there and are deleted |
| bubblewrap doesn't work with an actual agent, or on this machine | Nobody has tried it. `analyze` refuses without it, and the first approved run checks it. If the agent needs another file, adding it is a reviewed change that says why. If it can't work, the record goes back to the maintainer |
| The agent doesn't load the analysis skill | The first prompt names it, and a test checks that a stand-in agent receives it. The first approved run checks an actual one |
| The agent doesn't end when `analyze` does | Tests use a stand-in that keeps writing. If something still holds `run/agent.lock`, the next start ends it. The first approved run checks an actual agent |
| A clone or an export is missing something the scripts can't see, such as a branch that was never fetched | The guide says to fetch and export everything first. The developer has also said that nobody else wrote in the project |
| A name or a secret has a form the check doesn't know | The guide says so, and the developer sees the list before `send` |
| One surprise deletes hours of the developer's work | The guide says so before the first step. The adopted scope names this cost |
| A developer discards a good `SKILL.md`, and the new run fails or finds no rules | `discard` warns them first and waits for them to type `discard` (FR-067) |
| An agent in a later session changes the finished `SKILL.md` | The record accepts this while the file is loaded by hand (T7). It's a consideration for #1442, which would load it automatically |
| Too few projects qualify, or they have too few changes | `analyze` counts them before anything is sent, and the developer decides |
| The method misses reasoning, or invents it | It's scored apart from patterns. If it misses the bar, we report that and don't tune against the same case |
| A test prints planted private text in CI | The planted text is made up and marked as such |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution to check against | The repository has none | The gates above come from its own rules |
| One command that stays open for the whole run | Closing the terminal has to delete the evidence | With separate commands, nothing would be running between them |
| bubblewrap, which the developer has to install | The maintainer asked for the operating system to keep the agent away from the original projects | Landlock needs no install, but an agent got past it in our test (`research.md`, section 10). Written instructions don't stop an agent |
