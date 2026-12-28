# Implementation Plan: History analysis skill

**Branch**: `1438-history-analysis-skill` | **Date**: 2026-12-28 | **Spec**: `spec.md`
**Input**: `spec.md`, `design.md`, and three proposed records

This plan builds the reusable analysis skill, on made-up history only. The personalized `SKILL.md` is what a run produces, and #1305 owns the first real one. wfctl's activation of any skill is a separate issue.

This plan authorizes no work. Implementation, the paid runs, and any use of real history each need the maintainer's own approval.

## Summary

A developer runs `prepare` to approve what an agent may read. The agent reads only that, proposes candidates, and asks questions. The developer answers, and `finish` writes a private report and `SKILL.md` with only what they confirmed. `remove` takes content back out when a permission ends or something private turns up.

Scripts decide what can be sent, whether the evidence is real, and what gets written. The agent only reads and proposes. This split comes from the research, where an agent found the patterns by itself, but also sent a confidential file and saved rules nobody confirmed.

## Technical Context

**Language/Version**: Python 3.11 and 3.13, which CI runs
**Primary Dependencies**: none beyond the standard library. `git` has to be installed. `difftastic` is used if it's there
**Storage**: plain files in one private folder the developer names (`data-model.md`)
**Testing**: `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/ history_analysis/`, `uv run mypy`, and `uv run wfctl verify`
**Target Platform**: Linux and macOS terminals
**Project Type**: command-line tool with an agent skill
**Performance Goals**: none set. The research used 25 and 28 commits, and this version is for one developer's selected folders
**Constraints**: nothing private in the repository, the spec folder, the state folder, or test output. No network access. Minimal-complexity bias
**Scale/Scope**: three commands, one skill, one made-up example, and one independent validation case

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md`, the accepted records, and the testing policy.

- [x] Validation plan exists: `test-plan.md` names the tests, and `wfctl verify` runs the checks.
- [x] Complexity is justified: there's no new dependency. Each script exists because the research showed an agent failing without it, or because a criterion asks for it.
- [x] Ownership is stated: see the table below.
- [x] A failing test is committed before the code that makes it pass (`testing-policy.md`).
- [x] Nothing installs for every wfctl user (`design/1438-history-analysis-own-folder.md`).
- [x] Private output stays outside anything wfctl pushes (`review-reports-stay-local.md` is the closest precedent).
- [ ] The two level-2 records are accepted. They're `proposed`, and only the maintainer accepts them. **Tasks don't start until they are.**

### Who decides what

| Value | Decided by | Why nobody else can |
| --- | --- | --- |
| Which content can be sent | The developer, enforced by `prepare` | The history doesn't record who owns a folder. The agent would have to read content to judge it |
| Who made a choice | The developer | An account name doesn't show who thought of it |
| Whether a choice counts | #1371's rules, through `_rules.py` | A second copy could disagree with the approved one |
| Whether a quote is real | `finish` | The agent wrote the quote |
| Whether a rule is a preference | The developer, enforced by `finish` | Neither a pattern nor an agent's explanation shows what they prefer |
| What was made from a source | `came_from` on each item, checked by `finish` | `remove` can't work it out later from the text |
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
├── contracts/commands.md
├── contracts/validation.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
history_analysis/
├── README.md            the usage guide, the permission checklist, and the limits
├── __init__.py
├── __main__.py          reads the command and calls one of three modules
├── _terminal.py         checks for a person and reads the typed word
├── _sources.py          reads sources.toml and says what each permission allows
├── _git.py              reads commits, renames, and contents from Git
├── _exports.py          reads the GitHub and Gerrit JSON files
├── _prepare.py          builds the list, then the prepared folder
├── _rules.py            the only module that loads #1371's script
├── _store.py            reads and writes the private folder
├── _finish.py           checks candidates, then writes the report and SKILL.md
├── _remove.py           takes content out and recounts the rules
├── _score.py            scores the independent case
├── skill/SKILL.md       the analysis skill, which holds nobody's preferences
└── example/             made-up Git, GitHub, and Gerrit inputs

tests/
├── test_history_analysis_prepare.py
├── test_history_analysis_finish.py
├── test_history_analysis_remove.py
├── test_history_analysis_rules.py
├── test_history_analysis_score.py
└── test_history_analysis_package.py
```

These existing files change too: `pyproject.toml` (`[tool.mypy]`), `wfctl.json` (`verify` and `verify_light`), and `AGENTS.md`, to list the new folder.

**Structure Decision**: One top-level folder outside the wheel, as the level-3 record proposes. Test repositories are built by the tests in a temporary folder, so no repository is stored inside this one.

## How each part works

### `prepare`

It reads `sources.toml`, asks Git for each commit and its files, and sorts each file into "send" or "stays behind" with a reason. A file is sent only when every rule in FR-006 allows it. A change with one held file is held whole, until the developer clears the rest by name. After `send`, it copies the contents by their Git IDs, so what was listed is what's sent. It then starts the agent as a child process in the same terminal, and checks for a stop note until the agent ends. When a note appears, it ends the agent, waits for it to exit, and calls `_remove.py`. It handles the signals for Ctrl-C, a closed terminal, and a request to end the same way, checking for a note once the agent has exited. During a deletion it ignores all three, and a failed write to a closed terminal doesn't stop it. If the agent doesn't end when asked, `prepare` forces it to. It also saves the agent's process ID and start time in the private folder, so the next command after a crash can end the right process.

### The analysis skill

The agent follows four steps: read the changes, group choices that solved the same kind of problem, look for contrary examples and other explanations, and then write candidates and questions. It asks about a reason only where someone could disagree with it. If it finds content that looks private, it writes `stopped.md` with the change's ID, and `prepare` ends it. The instructions stay short, because longer ones made results worse in the research.

### `finish`

It treats `candidates.json` as untrusted. It checks every quote against the prepared change, asks `_rules.py` which choices count, and drops anything with fewer than three. It then shows each rule beside the developer's recorded words, and writes after `save`.

### `remove`

It writes down what it's about to do, does it, recounts every rule, and searches the folder for leftover text. If a crash stops it halfway, the next run of any command continues from that note. It changes only the private folder.

Nothing runs between commands. `__main__.py` deletes expired material before it calls any of the three modules. `prepare` and `finish` compare `sources.toml` with what's kept, and refuse if a withdrawal hasn't been handled.

### Validation

`_score.py` follows `contracts/validation.md`. It's tested on hand-written results, so the scoring is proven before any paid run.

## Order of work

1. **Folder and checks**: the empty package, the lint and type lists, and the packaging tests.
2. **`prepare`**, with every test for content staying behind. It needs nothing from #1371.
3. **`_rules.py`**, with #1371's examples. It waits for #1371's script to merge. Until then, its tests use a stand-in that refuses everything, so nothing can pass by accident.
4. **`finish`**, the report, and `SKILL.md`.
5. **`remove`**, with each kind of loss.
6. **The analysis skill, the example, and the usage guide.**
7. **Scoring**, on hand-written results.
8. **Stop here for the maintainer's approval of the paid runs.** Then the ten runs, in the order `contracts/validation.md` gives.
9. **Reconcile with #1371's approved procedure**, then release.

Steps 2 and 7 can run in parallel with the others.

## Reconciling with #1371

Its first independent check found four gaps. A second correction covers them and is being checked, so the text isn't final. This plan already follows it:

| Gap in the draft | What we do |
| --- | --- |
| The held-back rule covers words, and not code or earlier excerpts | Hold back the whole change, its copies, its review, and earlier excerpts. The second correction says the same |
| How far a coauthor line reaches | The commit's code and message stay Unknown until the developer names what they wrote. `_rules.py` passes the new `Commit` label |
| A coding claim on shared code | It has to rest on the developer's own part |
| Text from an earlier run | `remove` finds it through `came_from` |

The maintainer settled one question on 2026-12-28: content nobody permitted is deleted without a command. One is still open, on whether expired content can wait for the next command. If #1371 decides that it can't, `_remove.py` and one record change.

## Risks

| Risk | What we do about it |
| --- | --- |
| #1371 changes its rules after we build | One module uses them, and its tests run their examples |
| The agent's sessions land outside the private folder | The first approved run checks it, and `remove` says so when `agent/` is empty |
| Ending the agent doesn't work the same for every agent | Tests use a stand-in that keeps writing until it's ended. The first approved run checks a real one |
| Expired or withdrawn material stays because nobody runs a command | The storage date is at the top of the files an agent reads, and the guide says what to do. The record accepts the rest |
| The method misses reasoning, or invents it | It's scored apart from patterns. If it misses the bar, we report that and don't tune against the same case |
| A test prints planted private text in CI | The planted text is made up and marked as such |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution to check against | The repository has none | The gates above come from its own rules |
| A third command, `remove` | The maintainer asked for withdrawal to cover all retained and derived material | Doing it inside `finish` would leave content in place until the next analysis |
