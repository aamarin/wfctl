# Implementation Plan: History analysis skill

**Branch**: `1438-history-analysis-skill` | **Date**: 2026-12-29 | **Spec**: `spec.md`
**Input**: `spec.md`, `design.md`, three records, and #1371's procedure at `ba5eee4a`

This plan builds the reusable analysis skill, on made-up history only. The personalized `SKILL.md` is what a run produces, and #1305 owns the first real one. wfctl's activation of any skill is a separate issue.

This plan authorizes no work. Implementation, the paid runs, and any use of real history each need the maintainer's own approval.

## Summary

A developer runs `analyze`, which stays open for the whole run. It copies and checks the personal projects that nobody else wrote in, leaves out everything from 2023 on, waits for `send`, and starts the agent. The agent reads only the prepared material, proposes candidates, and asks questions. When the agent ends, `analyze` shows the result, writes a private report and `SKILL.md` after `save`, and deletes everything else. `discard` deletes a finished run.

Scripts decide what can be sent, whether the evidence is real, and what gets written. The agent only reads and proposes. This split comes from the research, where an agent found the patterns by itself, but also sent a confidential file and saved rules nobody confirmed.

## Technical Context

**Language/Version**: Python 3.11 and 3.13, which CI runs
**Primary Dependencies**: none beyond the standard library. `git` has to be installed. `difftastic` is used if it's there
**Storage**: plain files in `~/.local/share/history-analysis/` (`data-model.md`)
**Testing**: `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/ history_analysis/`, `uv run mypy`, and `uv run wfctl verify`
**Target Platform**: Linux and macOS terminals
**Project Type**: command-line tool with an agent skill
**Performance Goals**: none set. The research used 25 and 28 commits, and this version is for one developer's personal projects
**Constraints**: nothing private in the repository, the spec folder, the state folder, or test output. No network access. Minimal-complexity bias
**Scale/Scope**: two commands, one skill, one made-up example, and one independent validation case

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md`, the accepted records, and the testing policy.

- [x] Validation plan exists: `test-plan.md` names the tests, and `wfctl verify` runs the checks.
- [x] Complexity is justified: there's no new dependency. Each script exists because the research showed an agent failing without it, or because a criterion asks for it.
- [x] Ownership is stated: see the table below.
- [x] A failing test is committed before the code that makes it pass (`testing-policy.md`).
- [x] Nothing installs for every wfctl user (`design/1438-history-analysis-own-folder.md`).
- [x] Private output stays outside anything wfctl pushes (`review-reports-stay-local.md` is the closest precedent).
- [ ] Both level-2 records are accepted. `history-use-follows-permission` and `developer-approves-saved-guidance` are both `proposed`. The second one replaces `developer-confirms-run-preferences`. Only the maintainer accepts them. **The plan review and the tasks don't start until then.**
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
├── _check.py            checks the copies on this machine and builds the list
├── _prepare.py          writes the prepared material and starts the agent
├── _rules.py            the only module that loads #1371's script. It also applies the cutoff and the first version's other limits
├── _store.py            reads and writes the private folder
├── _finish.py           checks candidates, shows the result, and writes it after save
├── _cleanup.py          ends the agent, deletes a run, and finishes after a crash
├── _score.py            scores the independent case
├── skill/SKILL.md       the analysis skill, which holds nobody's preferences
└── example/             made-up Git, GitHub, and Gerrit inputs

tests/
├── test_history_analysis_prepare.py
├── test_history_analysis_finish.py
├── test_history_analysis_cleanup.py
├── test_history_analysis_rules.py
├── test_history_analysis_score.py
└── test_history_analysis_package.py
```

These existing files change too: `pyproject.toml` (`[tool.mypy]`), `wfctl.json` (`verify` and `verify_light`), and `AGENTS.md`, to list the new folder.

**Structure Decision**: One top-level folder outside the wheel, as the level-3 record proposes. Test repositories are built by the tests in a temporary folder, so no repository is stored inside this one.

## How each part works

### Before `send`

`analyze` first calls `_cleanup.py` to finish any deletion a crash left behind. It takes a file lock, so only one run is open at a time, and the system releases the lock if the process dies. It refuses to continue if a finished report or `SKILL.md` is there.

It refuses an agent that isn't on a short list of tested ones, except with `--example`. The list is empty until the first approved run on made-up history shows that the agent's sessions stay in `run/agent/` and are gone afterward.

It reads `sources.toml` and refuses a project that fails any part of FR-006. When the first copy starts, it moves the file into `run/`, so the answers are deleted with the run. It copies each remaining project with a local `git clone --mirror`, which takes every branch, and reads everything after that from the copy. If an export is missing a pull request, or there's no issue list for a project that was on GitHub, it leaves the whole project out.

`_check.py` then lists every account from commits, coauthor lines, issues, pull requests, reviews, and comments. The developer has already listed their own in `mine` and the bots, services, and AI tools in `not_people`. `analyze` asks about any other account. If one is or may be another person's, it deletes the run. It also lists the folders, file names, license headers, likely secrets, confidentiality notices, and names of AI tools, in every change, including the ones the cutoff leaves out. A sign that AI helped before the cutoff leaves out the project.

`_rules.py` leaves out each change dated January 1, 2023 or later, by the latest of its author date, commit date, last edit, and merge. A missing or doubtful date leaves it out too, and so does a bot. `analyze` prints the counts by project, and the developer types `send` or `finish`. After `finish`, it deletes the copies and writes a report with the counts and no `SKILL.md`.

If the list has both public and private projects, `analyze` refuses it unless `public_ran_short` is `yes`.

Likely secrets and notices are shown and don't hold back a file, because leaving out part of a project would bring back mixed sources. The developer takes the project off the list or approves it.

### While the agent runs

After `send`, `_prepare.py` writes the approved material and starts the agent as a child process in the same terminal. It saves both process IDs and start times, so the next start after a crash ends the right agent. It checks for a stop note until the agent ends.

`analyze` handles the signals for Ctrl-C, a closed terminal, and a request to end, starting before it makes the first copy. Each one ends the agent, forcibly if needed, and deletes `run/`. During a deletion it ignores all three, and a failed write to a closed terminal doesn't stop it.

### The analysis skill

The agent follows five steps: read the changes, ask the developer about each choice, group choices that solved the same kind of problem, look for contrary examples and other explanations, and then write candidates and questions. For each choice, it asks which parts they wrote themselves, whether they shaped it, and whether anything required it. It looks for names, including ordinary variables and functions, how responsibilities are divided, and when a new abstraction was chosen over a simpler version. For each candidate, it asks whether the preference still holds and where it came from. A rule that came from an old framework and still holds is worded without the framework. It asks about a reason only where someone could disagree with it. If it finds content that is or may be private or someone else's, or the developer says a permission ended, it writes `stopped.md`, and `analyze` ends it. The instructions stay short, because longer ones made results worse in the research.

### After the agent ends

`_finish.py` treats `candidates.json` as untrusted. It checks every quote against the prepared change, asks `_rules.py` which choices count, and drops anything with fewer than three. It keeps a rule in the report if `still_holds` isn't `yes` or `came_from` is `not sure`. It saves a description only with a rule it explains. It refuses text for the report or `SKILL.md` that has eight words in a row from the prepared material, or a name from the account list or `never_write`. In `SKILL.md`, it also refuses a private project's name, path, or commit ID. The developer can type `back` to have the agent reword it. Eight is our starting point, and the tests check it against the made-up example.

After `save`, it writes both files to `run/result/`. `_cleanup.py` deletes everything else in `run/` and checks that it's gone. Only then does `result/` move to its final place. If the power fails before that move, the next start deletes the run, as it does after any crash.

### `discard`

It deletes any leftover `run/`. If a run is open, it sends that process the request to end, and waits for the lock.

If `result/` has a finished report or `SKILL.md`, it prints the warning in `contracts/commands.md` and waits for the developer to type `discard`. Any other answer, Ctrl-C, or a closed terminal leaves both files as they are. The warning text is one constant, and `analyze` prints it too when it refuses to start (FR-067).

Nothing runs after either command exits.

### Using the result later

Loading the file needs no code. A finished `SKILL.md` is a plain file that names no model and no end date, so any later session can load it by its path. The usage guide says when the developer has to stop using it (FR-065), including when a choice that counted turns out not to be theirs, since nothing is running that could notice.

### Validation

`_score.py` follows `contracts/validation.md`. It's tested on hand-written results, so the scoring is proven before any paid run.

## Order of work

1. **Folder and checks**: the empty package, the lint and type lists, and the packaging tests.
2. **Cleanup and signals**, so that every later step already deletes what it makes.
3. **The source list, the copy, and the check**, with every test for content staying behind. None of it needs #1371.
4. **`_rules.py`**, with #1371's examples. It waits for #1371's branch to merge, since the script isn't on `main` yet. Until then, its tests use a stand-in that refuses everything, so nothing can pass by accident.
5. **The last step**: the evidence checks, the report, and `SKILL.md`.
6. **The analysis skill, the example, and the usage guide.** The example has an old framework that required some choices, a preference from the same code that still holds, a project with one comment from another person, and changes on both sides of the cutoff.
7. **Scoring**, on hand-written results.
8. **Stop here for the maintainer's approval of the paid runs.** Then the ten runs, in the order `contracts/validation.md` gives.
9. **Release**, once #1371's examples pass here. If #1371's text changes after `ba5eee4a`, compare it with this plan and both architecture records first. A material change to either record goes back to the maintainer for acceptance.

Step 7 can run in parallel with the others.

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
| `Source.copied` | `complete` only if every branch, pull request, and the issue list was copied |
| `Source.ai_help` | `ai_before_2023`, changed to `helped` if a sign turns up |
| `Change.dated` | The latest date on any part of the change, compared with January 1, 2023 |
| `Change.agent` | `not_people`, any sign of a bot or an AI tool, and the developer's answer |
| `Record.answer`, `Record.disputed` | What the developer said they wrote, and anything that says otherwise |
| `Record.kind`, `Record.shows_choice` | Whether the piece is code or words, and whether its quote is real and shows the choice |
| `Choice.contributions`, `Choice.shaping_conflict` | What the developer says they did, and anything that says otherwise |
| `Choice.alternative`, `Choice.constraint`, `Choice.independent` | The agent's notes and the developer's answers. A sign they haven't explained is `unknown` |
| The reason given to `discard` | The stop note's kind, what `analyze` found, or what the developer picked. "No longer needed" isn't a loss, so it's never passed to the script |

The script doesn't cover the threshold of three or what `SKILL.md` may contain. `_rules.py` applies the first, and `_finish.py` checks the second. It doesn't cover the limit on runs either, and neither do we, since that limit belongs to #1305's evaluation.

## Risks

| Risk | What we do about it |
| --- | --- |
| #1371 changes its rules after we build, or a later version widens them | One module uses them, and its tests run their examples |
| A limit of the first evaluation becomes permanent by accident | `spec.md` lists the three kinds of rule, and a test checks that nothing limits the number of runs |
| An old habit becomes a rule for new code | The developer says whether it still holds and where it came from, and the rule leaves out the old tool |
| The developer forgets that AI helped before 2023 | The check looks for the names of AI tools in every change. It can miss other words (T6), and `discard` covers what comes up later |
| The agent's sessions land outside the private folder, so they can't be deleted | Nobody has tested it. `analyze` refuses real projects until the first approved run on made-up history shows that they stay there and are deleted |
| Ending the agent doesn't work the same for every agent | Tests use a stand-in that keeps writing until it's ended. The first approved run checks a real one |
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
