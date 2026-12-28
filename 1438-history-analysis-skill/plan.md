# Implementation Plan: History analysis skill

**Branch**: `1438-history-analysis-skill` | **Date**: 2026-12-28 | **Spec**: `spec.md`
**Input**: `spec.md`, `design.md`, and three records

This plan builds the reusable analysis skill, on made-up history only. The personalized `SKILL.md` is what a run produces, and #1305 owns the first real one. wfctl's activation of any skill is a separate issue.

This plan authorizes no work. Implementation, the paid runs, and any use of real history each need the maintainer's own approval.

## Summary

A developer runs `analyze`, which stays open for the whole run. It copies and checks their personal projects, waits for `send`, and starts the agent. The agent reads only the prepared material, proposes candidates, and asks questions. When the agent ends, `analyze` shows the result, writes a private report and `SKILL.md` after `save`, and deletes everything else. `discard` deletes a finished run.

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
- [ ] Both level-2 records are accepted. `developer-confirms-run-preferences` is. `history-use-follows-permission` is `proposed`, and waits until #1371's problems are settled and the maintainer approves its procedure. Only the maintainer accepts them. **Tasks don't start until then.**

### Who decides what

| Value | Decided by | Why nobody else can |
| --- | --- | --- |
| Which content can be sent | The developer, enforced by `analyze` | The history doesn't record who owns a project's content. The agent would have to read it to judge |
| Who made a choice | The developer | An account name doesn't show who thought of it |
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
├── _exports.py          reads the GitHub and Gerrit JSON files
├── _check.py            checks the copies on this machine and builds the list
├── _prepare.py          writes the prepared material and starts the agent
├── _rules.py            the only module that loads #1371's script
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

It reads `sources.toml` and refuses a project that fails any part of FR-006. When the first copy starts, it moves the file into `run/`, so the answers are deleted with the run. It copies each remaining project with a single-branch local `git clone` at a fixed commit, and reads everything after that from the copy. `_check.py` then lists the authors, folders, file names, license headers, likely secrets, and confidentiality notices. A private project with an author who isn't listed as agreed is refused here, since the authors come from the history. It counts the commits that could qualify, by project and period.

Likely secrets and notices are shown and don't hold back a file, because leaving out part of a project would bring back mixed sources. The developer takes the project off the list or approves it.

### While the agent runs

After `send`, `_prepare.py` writes the approved material and starts the agent as a child process in the same terminal. It saves both process IDs and start times, so the next start after a crash ends the right agent. It checks for a stop note until the agent ends.

`analyze` handles the signals for Ctrl-C, a closed terminal, and a request to end, starting before it makes the first copy. Each one ends the agent, forcibly if needed, and deletes `run/`. During a deletion it ignores all three, and a failed write to a closed terminal doesn't stop it.

### The analysis skill

The agent follows four steps: read the changes, group choices that solved the same kind of problem, look for contrary examples and other explanations, and then write candidates and questions. It asks about a reason only where someone could disagree with it. If it finds content that looks private, or the developer says a permission ended, it writes `stopped.md`, and `analyze` ends it. The instructions stay short, because longer ones made results worse in the research.

### After the agent ends

`_finish.py` treats `candidates.json` as untrusted. It checks every quote against the prepared change, asks `_rules.py` which choices count, and drops anything with fewer than three. It refuses text for the report or `SKILL.md` that has eight words in a row from the prepared material, or a name from the author list. In `SKILL.md`, it also refuses a private project's name, path, or commit ID. The developer can type `back` to have the agent reword it. Eight is our starting point, and the tests check it against the made-up example.

After `save`, it writes both files to `run/result/`. `_cleanup.py` deletes everything else in `run/` and checks that it's gone. Only then does `result/` move to its final place. If the power fails before that move, the next start deletes the run, as it does after any crash.

### `discard`

It deletes any leftover `run/`. If a run is open, it sends that process the request to end, and waits for the lock.

If `result/` has a finished report or `SKILL.md`, it prints the warning in `contracts/commands.md` and waits for the developer to type `discard`. Any other answer, Ctrl-C, or a closed terminal leaves both files as they are. The warning text is one constant, and `analyze` prints it too when it refuses to start (FR-067).

Nothing runs after either command exits.

### Using the result later

Loading the file needs no code. A finished `SKILL.md` is a plain file that names no model and no end date, so any later session can load it by its path. The usage guide says when the developer has to stop using it (FR-065), since nothing is running that could notice.

### Validation

`_score.py` follows `contracts/validation.md`. It's tested on hand-written results, so the scoring is proven before any paid run.

## Order of work

1. **Folder and checks**: the empty package, the lint and type lists, and the packaging tests.
2. **Cleanup and signals**, so that every later step already deletes what it makes.
3. **The source list, the copy, and the check**, with every test for content staying behind. None of it needs #1371.
4. **`_rules.py`**, with #1371's examples. It waits for #1371's rewritten script to merge, since the label names will change. Until then, its tests use a stand-in that refuses everything, so nothing can pass by accident.
5. **The last step**: the evidence checks, the report, and `SKILL.md`.
6. **The analysis skill, the example, and the usage guide.**
7. **Scoring**, on hand-written results.
8. **Stop here for the maintainer's approval of the paid runs.** Then the ten runs, in the order `contracts/validation.md` gives.
9. **Reconcile with #1371's approved procedure**, then release. This includes both architecture records. A material change to either one goes back to the maintainer for acceptance.

Step 7 can run in parallel with the others.

## Reconciling with #1371

Three independent checks found material problems in #1371's broader rules. On 2026-12-28, the maintainer adopted a narrower first version for both issues, described in `narrow-first-version.md` in #1371's spec folder. This plan follows that file. #1371 rewrote its procedure and script at `b2cd1f10`. We compared this plan with steps 1 to 8 of that version, and it follows them. An independent check then found material problems in them on 2026-12-28, in how projects are copied, who wrote a commit, and periods. We compare this plan again once they're corrected. Three things still wait:

| What waits | Why |
| --- | --- |
| Merging code that uses the script's labels | They'll change when the problems from the independent check are corrected |
| The expected results of #1371's examples | They're in the same script and tests, and can change with it |
| The release | The corrected version needs the maintainer's approval |

This is how `_rules.py` fills in the script's labels:

| Label | Where it comes from |
| --- | --- |
| `Source.kind` | `repository` for a project, and `pull_requests` for its GitHub export. The made-up Gerrit reviews use `pull_requests` too |
| `Source.owner`, `public`, `contributors` | `owner`, `client_material`, `visibility`, and `contributors_agreed` in `sources.toml`, checked against the authors in the history |
| `Source.permission` | `granted` only if access, model analysis, and storage are all granted |
| `Commit` | The author and coauthor lines, `my_emails`, and the developer's answer about who wrote it |
| `Record` and `Choice` | The candidate, and the developer's answers |
| The reason given to `discard` | The stop note's kind, or what `analyze` found |

## Risks

| Risk | What we do about it |
| --- | --- |
| #1371 changes its rules after we build | One module uses them, and its tests run their examples |
| The agent's sessions land outside the private folder, so they can't be deleted | Nobody has tested it. `analyze` refuses real projects until the first approved run on made-up history shows that they stay there and are deleted |
| Ending the agent doesn't work the same for every agent | Tests use a stand-in that keeps writing until it's ended. The first approved run checks a real one |
| One surprise deletes hours of the developer's work | The guide says so before the first step. The adopted scope names this cost |
| A developer discards a good `SKILL.md`, and the new run fails or finds no rules | `discard` warns them first and waits for them to type `discard` (FR-067) |
| An agent in a later session changes the finished `SKILL.md` | The maintainer accepted this while the file is loaded by hand (T7). It's a consideration for #1442, which would load it automatically |
| Personal projects have too few commits | `analyze` counts them before anything is sent |
| The method misses reasoning, or invents it | It's scored apart from patterns. If it misses the bar, we report that and don't tune against the same case |
| A test prints planted private text in CI | The planted text is made up and marked as such |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution to check against | The repository has none | The gates above come from its own rules |
| One command that stays open for the whole run | Closing the terminal has to delete the evidence | With separate commands, nothing would be running between them |
