# Implementation Plan: Live scenario results never save a secret

**Branch**: `1432-scenario-secrets` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the accepted records `scenario-secrets-removed-first` and `scenario-results-kept-with-state`

## Summary

The live scenario runner stops writing attempts straight into the state folder, which a hook pushes. It collects each attempt in a private temporary folder, removes the secrets, searches the clean copy again, and only then stores it. If it can't show that the copy is clean, it stores nothing the session produced.

The work has five parts, in the order they're built:

1. **Find and remove secrets.** A new module finds the known secrets in every form and calls gitleaks for the rest.
2. **Clean a finished attempt.** A second new module opens every file an attempt saves, writes the clean copy, and searches it again.
3. **Keep results honest.** A check whose finding changes after a removal waits for the maintainer, on the first look and on every later one.
4. **Give a session less.** A session gets a short list of variables, an empty home folder, and only the short-lived Claude token.
5. **Join it up.** The runner checks everything before paying, collects outside the state folder, stores or discards each attempt, and leaves no raw file behind, including after `kill -9`.

No live scenario runs until all five are in. Parts 1 to 3 change nothing a run does until part 5 uses them, so they can be reviewed on their own.

## Technical Context

**Language/Version**: Python 3.11 and 3.13, as CI runs
**Primary Dependencies**: The standard library, plus the programs the runner starts: gitleaks 8.30.1 (new), and `strace`, `git`, and `ps` with `pkill` (already on the machine). wfctl's own dependencies don't change
**Storage**: Files. Raw and clean copies are in a temporary folder, and stored attempts are in `.live-scenarios` in the state folder
**Testing**: `pytest` with a stand-in `claude`, `gh`, and Claude login, and the real gitleaks, `git`, and `strace`. No test starts an agent session
**Target Platform**: Linux, as the runner already requires
**Project Type**: A developer tool in `live_scenarios/`, which the wheel leaves out
**Performance Goals**: Cleaning an attempt with 10 MB of opened text takes under 30 seconds, and one gitleaks call has a 120 second limit (research R2)
**Constraints**: Tests hold no text that a scanner would report, so every made-up secret is built at run time. Messages never show a value
**Scale/Scope**: One maintainer, 11 scenarios, and about 247 saved examples. Two new modules, five changed ones, and three new test files

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-checked after Phase 1 design._

This repository has no constitution. These gates come from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: `uv run wfctl verify` runs the tests, ruff, mypy, the release note check, and the import check. `test-plan.md` names each new test.
- [x] Complexity is justified: gitleaks and the cleanup command each have a measured reason under Complexity Tracking.
- [x] Ownership is stated: the table below names who computes each new value.
- [x] The threat model was accepted before the code (`security-change-needs-threat-model`). The maintainer accepted it on 2026-12-30.
- [x] A failing test is committed before the code that makes it pass (`testing-policy`).
- [x] The change ships nothing to wfctl's users, so its release note is `changes/1432.none.md`.
- [x] No import between wfctl's contexts changes, since the work is outside `wfctl/`.

### Ownership

| Value | Computed by | Why nothing else can |
| --- | --- | --- |
| What the known secrets are | `_secrets.py`, from the maintainer's machine | The agent under test must not learn them, and a saved file can't hold them |
| Whether an attempt is clean | `_cleaning.py`, from the clean copy on the disk | The pass that removed the secrets can't check itself |
| Whether a removal changed a finding | `_look.py`, while both copies exist | The raw files are deleted afterward |
| Whether an attempt started | `run.json`, written by `_runner.py` before the first session | A killed runner can't write it later |
| Whether a repository is private | GitHub | An address doesn't show it |

## Project Structure

### Documentation (this feature)

```text
<spec folder>/1432-scenario-secrets/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── test-plan.md
├── contracts/
│   ├── cli.md
│   └── scanner.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
live_scenarios/
├── _secrets.py                 # new: known secrets, their forms, the gitleaks call
├── _cleaning.py                # new: open, clean, search again, and store
├── gitleaks.toml               # new: turns on gitleaks' default rules, and nothing else
├── _look.py                    # compares two looks, applies the rule to a later one, and names `no login`
├── _results.py                 # reads `attempts` in run.json, and uses the later-look rule
├── _attempt.py                 # `SavedRun` records a start and a reason
├── _starts.py                  # shares `joined`, and `RECORDER` gets `--kill-on-exit` and `-s 131072`
├── _runner.py                  # checks before paying, collects, stores, and cleans up
├── _cli.py                     # names the destination, and searches a recommendation
├── fixtures/_repository.py     # the allowed variables and the empty home folder
└── README.md
tests/
├── test_live_scenarios_secrets.py     # new: part 1
├── test_live_scenarios_cleaning.py    # new: parts 2 and 3
├── test_live_scenarios_storing.py     # new: parts 4 and 5
└── live_scenarios_support.py          # stand-ins for `gh` and the login file
.github/workflows/ci.yml        # installs gitleaks in the `test` job
changes/1432.none.md
```

**Structure Decision**: The two new modules are the ones `design.md` names. The new tests get files of their own, because #1346's branch edits the existing ones.

## Phase 0: Research

`research.md` holds 13 decisions. These four shape the code most:

1. gitleaks runs once for each pass, in an empty folder, with its own settings file and only `PATH` in its environment (R1). Three other setups each hid a token.
2. A value gitleaks finds is treated as a known secret from then on, so its encoded copies are removed too (R3).
3. `git cat-file` exits 0 on a damaged object, so the pass reads its error output (R5).
4. Every temporary file goes inside the run's folder, since a check's unpacked archive in `/tmp` would outlive a killed runner (R9).

## Phase 1: Design

### Part 1: `_secrets.py`

1. `Known` holds the names and values, built from the three sources in research R8. Its `repr` shows only the names, so a traceback can't show a value.
2. `forms(value)` gives each form in the data model. A base64 or hexadecimal form is also found when line breaks split it, and the whole run becomes one marker. The `base64` command starts a new line every 76 characters, and `xxd -p` every 60, so a Claude login never fits on one line. A line break is a newline, a carriage return, or either one as JSON escapes it. In a trial, this found a made-up login in every output of both commands and changed none of the saved examples.
3. `search(texts)` joins the texts, calls gitleaks once, and adds our own pattern for a Claude login, which it also looks for in decoded base64. It raises `SearchFailed` for every result that `contracts/scanner.md` doesn't call finished.
4. `check_scanner()` runs the test before each attempt.
5. `session_token()` gives the token, or the reason there isn't one. A token from `CLAUDE_CODE_OAUTH_TOKEN` has no known end, so only one from the login file is checked for the hour.
6. Once the whole values are removed, each piece of a login is removed too. A piece is 16 or more characters in a row, as they appear in the login. The marker is the login's own.
   1. A login here is a value from Claude's login file, the GitHub login, or the Claude token the session gets. Other variables keep the whole-value rule, since one can hold ordinary text such as a path.
   2. The limit is 16 because the fixed start of a Claude login, `sk-ant-oat01-`, has 13 characters. An ordinary mention of the format stays.
   3. The rule is part of the same search, so it also applies to Git history, to the second search, and to a recommendation.

### Part 2: `_cleaning.py`

1. `opened(folder)` walks every file on the disk and gives each text with its place, as `contracts/scanner.md` lists. It raises `Unreadable` for a file it can't open.
2. `clean(raw, to, known)` collects what gitleaks finds, then stops with `secret in history` if any secret is in a place that can't be changed. Otherwise, it writes the clean copy and replaces the IDs of the files it changed (R6). A file in `versions/` is named by its Git ID, so it's renamed to its new one. `clean` returns the names it removed and the full list of known secrets, including each value gitleaks found.
3. `verify(folder, known)` opens the clean copy from the start and searches it again, with the list `clean` returned.
4. `store(clean, to)` copies to `.partial` in the run's folder and renames it. If that fails, it deletes `.partial`.
5. The pass's own `git cat-file` call uses the environment `GitData._git` uses today, so a repository the agent configured can't start a program. Git reads the loose objects and the packs under `objects/`. The pass searches every other file there as bytes, including a pack's `.idx` and `.keep` files and what's in `info/`. A leftover that Git doesn't list, such as `tmp_obj_*`, is decompressed first, and keeps the attempt from being stored if that fails.
6. gitleaks and `git cat-file` each start in a session of their own. Otherwise, Ctrl-C in the terminal would end them too, and a paid attempt would be lost.

### Part 3: `_look.py` and `_results.py`

1. `changed_by_removal(raw, clean)` compares two looks and gives the findings to save, as the data model describes.
2. `look_again(attempt, checks)` applies the same rule against the first saved steps. `check_again` and `judge` both call it, so `recheck` and `compare` can't disagree.
3. A failure that was already saved still counts, as `scenario-results-kept-with-state` says. If a changed check later finds a pass in an attempt with a removal, the report shows the failure and lists the check as review pending.
4. `judge` reads the run's `attempts` to say whether a missing attempt started, why it wasn't stored, and what it cost.

### Part 4: `fixtures/_repository.py`

1. `_DROPPED` and `_KEPT` are replaced by the list in `design.md`.
2. Each session gets a home folder of its own, `homes/<n>/` in the attempt's folder, and it starts empty. The messages of one session share it, since `--resume` reads the transcript there. Build commands use `homes/build/`, so nothing they leave reaches a session.
3. Only `_message` adds the Claude token, so no build command and no wfctl call gets it.
4. `_own_settings`, which finds subagent transcripts and the maintainer's own skills, reads the session's home.

### Part 5: `_runner.py` and `_cli.py`

Before the first session, the run checks the programs, the scanner, the login, and the push addresses, and prints the plan. Then, for each attempt:

1. Check the scanner and the token again. If either fails, stop the run.
2. Write `started` to `run.json`. If that fails, stop the run.
3. Run the sessions, and collect in `raw/`. Read the known secrets before and after each one. If the token is too short for a later session, end the attempt there. It goes through the steps below as one that stopped early, with `no login` as the reason it stopped, and then the run stops. `_look.STOPS` gets that reason, and `no setup` from the table below.
4. Save `outcome.json` in `raw/`, and run the checks on it. The text of a refused call and of an error is saved whole. Today, the runner cuts both to 200 characters first, and a cut inside a secret leaves a piece that no search finds. `_results` and `_look` now shorten that text only when they show it.
5. Clean, run the checks on the clean copy, and save the findings and `removed` there.
6. Verify, and then store.
7. Make the attempt's folders writable, since a session can leave a read-only one, and delete them.

A failure in steps 3 to 6 deletes `.partial`, stores nothing, and records one reason. The handler covers every exception and prints only the reason, since an error's text can quote a file. These are the failures while the sessions run:

| Failure in step 3 | Reason | Then |
| --- | --- | --- |
| The first session can't be set up | `not set up` | The run goes on, as today |
| A later session can't be set up | None. The attempt is stored as one that stopped early, with `no setup` as the reason it stopped | The run goes on, as today |
| The watcher or the transcript can't save a file | `broke off` | The run goes on, as today |
| A login file can't be read after a session | `search failed` | The run stops |

`broke off` is a new reason: part of the evidence was lost. The attempt isn't stored, because a check could read missing evidence as something the agent didn't do. When a later session can't be set up, nothing is lost, since the earlier session's evidence is complete. `scenario-results-kept-with-state` keeps such an attempt. The cost is the total of the sessions that reported one, or unknown if a session that started didn't.

The program record keeps up to 131,072 characters of each argument instead of 65,536. Linux allows no longer argument, so `strace` never cuts one in the middle of a secret.

The cleanup command starts before the first session. It's `sh` in a session of its own, waiting on a pipe from the runner. When the pipe closes, it does three things, over and over for at least 2 seconds:

1. End any `strace` whose command line names the temporary folder. With `--kill-on-exit`, the kernel then ends every program that `strace` follows, including the ones in groups of their own.
2. Make the temporary folder and `.partial` writable.
3. Delete both.

It stops once both are gone, or after a minute. Python doesn't pass the pipe to other programs, so a running session can't hold it open.

`design.md` had the kernel end the session, through `setpriv`. That doesn't work with the runner's `-DD` option, which makes the session and `strace` separate processes: in 5 of 5 kills, the session's programs kept running. We keep `-DD`, since it's what lets the runner stop a session without cutting its record off. In 12 of 12 kills with the steps above, nothing was left, including a read-only folder and programs started with `setsid`. `setpriv` isn't needed anymore.

`recommend` searches the note before it saves it.

### What this replaces in the other planning files

The plan review of 2026-12-30 led to these changes. Where another file differs, this plan is right:

| File | What it says | What applies |
| --- | --- | --- |
| `research.md` R10, `contracts/cli.md` | `setpriv` ends the session, and the run needs it | The cleanup command ends it, and the run needs `pkill` |
| `research.md` R6 | Replaces old IDs in text files | It also renames files in `versions/` |
| `data-model.md`, the temporary folder | One `home/` for each attempt | `homes/<n>/` for each session, and `homes/build/` |
| `data-model.md`, Reasons | Five reasons | Also `broke off`, which reads as "part of the attempt's evidence was lost" |
| `design.md`, Publication boundaries and Interruption and cleanup | Five reasons, and `setpriv` ends the session | Also `broke off`, and the cleanup command ends the session |
| `data-model.md`, Known secret | Only whole values are removed | Pieces of a login with 16 or more characters are removed too, and so are base64 and hexadecimal forms with line breaks inside them |
| `data-model.md`, `outcome.json` | Only `removed` is new | `stopped` can also be `no login` or `no setup` |

### Design records

`docs/architecture/design/1432-clean-finished-attempt.md` decides that an attempt is cleaned once, after its last session. Part 2 follows it.

### Order of the work

1. Merge `main` (R13), and add gitleaks to CI. The maintainer is asked before gitleaks is installed on their machine (R12).
2. Part 1, then part 2. Parts 3 and 4 don't depend on them or on each other.
3. Part 5, and then the README and the release note.

Each part commits its failing tests first.

## Risks

1. **A real session may need a variable or a file we removed.** No offline test can show this. The first paid run does, and it needs its own approval.
2. **An attempt can be lost to a file the pass can't open**, such as a `.zip` the agent made. The scenarios don't ask for one, and the run's record gives the reason.
3. **A piece of a login can be left where text was cut.** Claude Code shortens very long output itself, and a session that's ended partway can leave half a line. The runner removes a piece of a known login if it has 16 or more characters. A shorter piece can stay, and so can an encoded piece or a piece of a secret the runner doesn't know. The README says so.
4. **#1346's branch edits `README.md` and the runner's tests.** Whichever merges second has to resolve the README.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records | This repository has no `.specify/memory/constitution.md` | A gate from another project would check rules this one doesn't have |
| gitleaks, a new program the runner needs | Common token formats that we have no known value for | Our own list found 41 of 211 samples |
| Our own search beside gitleaks | Known secrets in every form | gitleaks found 18 of 65 known secrets and never the Claude login |
| A cleanup command in a separate process | `kill -9` leaves raw credentials on the disk and the session running | Deleting leftovers at the next run could leave them for weeks. Having the kernel end the session failed in 5 of 5 kills |

## Open for the maintainer

- **PR-027:** whether a cut piece of a login can be stored, or the runner has to remove it too. `test-plan.md` § Escalations has the question as E1.
  - Answered by the maintainer: "Include the proposed protection for truncated credentials of 16 or more characters and its regression tests." (Claude Code conversation, 2026-12-30.) Part 1 has the rule.

## Reassessment

### Delivery

The second plan review found 11 problems, and fixes from the first round caused two of the material ones: PR-032 and PR-036. That's why the whole delivery was reassessed before the next fix.

1. **The criteria:** all four have planned tests. No code exists yet, so none is met.
2. **The design:** it still fits. The reviewers found no part to remove, and the cleanup command held in their 65 kills.
3. **Who owns each rule:** no owner changes. PR-036 came from a new rule for something `scenario-results-kept-with-state` already decides, so the fix goes back to that record's rule.
4. **The size:** the test plan is long because each protection in the threat model needs a test that fails without it. No case covers something the issue doesn't ask for.
5. **The scope:** it stays as agreed.

Choice: continue, with the design as it is.
