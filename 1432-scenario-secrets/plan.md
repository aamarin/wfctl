# Implementation Plan: Live scenario evidence stays private, and only fixed results sync

**Branch**: `1432-scenario-secrets` | **Date**: 2026-12-31 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the accepted records `scenario-evidence-stays-local` and `scenario-results-from-evidence`

## Summary

The live scenario runner stops cleaning evidence. It writes each attempt straight into wfctl's private folder and leaves it there. Beside it, the runner writes a record with fixed fields, and the measurement sync sends only that record to the private repository the maintainer named.

The work has five parts, in the order they're built:

1. **Remove the cleaning.** Delete the search, the cleaning, the state repository's privacy check, and their tests.
2. **Keep evidence here.** Write each attempt in the private folder, and compute its digest.
3. **Write the record.** One function checks each field and writes `record.json`.
4. **Send the record.** The measurement sync gets one function that checks the repository and one that sends files other than measurements, and measurements use both.
5. **Label results.** Reports and comparisons say what was checked again and what was only recorded.

The maintainer accepted both records and approved implementation on 2026-12-31. No live scenario runs until all five parts are merged and the maintainer approves a run.

## Technical Context

**Language/Version**: Python 3.11 and 3.13, as CI runs
**Primary Dependencies**: The standard library, `wfctl.core` for the private folder, and `wfctl.evidence` for the sync. The programs a run needs are `strace`, `git`, `ps`, and `pkill`. gitleaks is no longer one
**Storage**: Files. Evidence and records are in the private folder, and a copy of each record is in the private repository
**Testing**: `pytest` with a stand-in `claude` and Claude login, a local bare repository as the private one, and the real `git` and `strace`. No test starts an agent session or uses the network
**Target Platform**: Linux, as the runner already requires
**Project Type**: A developer tool in `live_scenarios/`, which the wheel leaves out, two functions in `wfctl/evidence/`, and one moved to `wfctl/session/`
**Performance Goals**: None. Nothing is searched, and the digest reads each file once
**Constraints**: No message shows a value that broke its rule. Made-up secrets are built at run time
**Scale/Scope**: One maintainer, 12 scenarios, and 258 saved examples

## Constitution Check

_GATE: Must pass before implementation._

This repository has no constitution. These gates come from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: `uv run wfctl verify`, and `test-plan.md` names each test.
- [x] Complexity is justified: the change removes about 1,250 lines of production code and adds 400 to 500.
- [x] Ownership is stated: the table below names who computes each value.
- [x] The threat model is accepted before the code (`security-change-needs-threat-model`). The maintainer accepted `scenario-evidence-stays-local` on 2026-12-31.
- [x] A failing test is committed before the code that makes it pass (`testing-policy`). Deleting code and its tests needs none.
- [x] The change ships nothing a wfctl user notices, so its release note stays `changes/1432.none.md`, with new text.
- [x] No import between wfctl's contexts changes. The new functions stay in `evidence` and `session`, and `live_scenarios/` isn't a context.
- [x] One module in `live_scenarios/` imports wfctl, which `design/1245-checks-read-saved-attempts.md` ruled out. That record is still proposed, and it now names the exception (see Part 2).

### Ownership

| Value | Computed by | Why nothing else can |
| --- | --- | --- |
| Whether a value belongs in the record | `_record.py`, from the rules in `data-model.md` | The agent under test wrote what's being kept out |
| Whether a folder is safe for evidence | `open_private_folder` in `wfctl.core` | It already decides this for reviews and measurements |
| Whether a repository can hold a record | `_problem` in the measurement sync, once the maintainer named it | A second check could disagree with it |
| Whether evidence changed | `_storage.py`, from the digest in the record | The evidence can't vouch for itself |
| What every check found, each time | The record | `steps/` holds the same results with quotes, and a deleted file there would hide a failure |
| Whether a run is still going | The lock its runner holds | A saved flag would stay after a kill |
| Which label a result gets | `_results.py`, each time it prints | A saved label would be wrong once the evidence is deleted |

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
├── tasks.md
├── delivery.md
└── contracts/cli.md
```

### Source Code (repository root)

```text
live_scenarios/
├── _cleaning.py, _secrets.py, _destination.py, gitleaks.toml    # deleted
├── _login.py                   # new: the session's token, kept from _secrets.py
├── _record.py                  # new: the fields, their rules, the writer, and the reader
├── _storage.py                 # new: the private folder, the lock, the digest, and the send. The only module here that imports wfctl
├── _attempt.py                 # archives keep every file again
├── _look.py                    # loses the comparison of raw and clean results
├── _results.py                 # labels, and a comparison from records
├── _runner.py                  # writes evidence in place, and the record after each attempt
├── _cli.py                     # the plan's new lines, and the send
└── README.md
wfctl/evidence/_measure/_sync.py    # two new functions, over the checks it already makes
wfctl/evidence/_measure/__init__.py, wfctl/evidence/__init__.py    # export both
wfctl/session/_state_store.py, wfctl/session/__init__.py    # `state_repos`, moved from cli.py
wfctl/cli.py                    # calls `session.state_repos`
tests/
├── test_live_scenarios_secrets.py, test_live_scenarios_cleaning.py    # deleted
├── test_live_scenarios_storing.py      # keeps the sessions, kills, logins, and costs
├── test_live_scenarios_record.py       # new: parts 2, 3, and 5
├── test_live_scenarios_sending.py      # new: part 4 for the runner
├── test_live_scenarios_cli.py          # the import rule names its one exception
└── test_measure_sync.py                # one new test for the shared checks
.github/workflows/ci.yml        # no longer installs gitleaks and xxd
changes/1432.none.md
```

**Structure Decision**: `_record.py` is the only module that writes a file that syncs, so a reviewer reads one file to see what can leave the machine.

## Phase 0: Research

`research.md` holds 6 decisions. These two shape the code most:

1. The runner reuses the measurement sync, not the state repository (R1). `measurements-stay-private` keeps measurements out of the state repository.
2. Evidence sits beside the projects' folders in the private folder, not inside one (R2). The measurement sync searches inside.

## Phase 1: Design

### Part 1: Remove the cleaning

1. Delete `_cleaning.py`, `_destination.py`, `gitleaks.toml`, `tests/test_live_scenarios_cleaning.py`, and `tests/test_live_scenarios_secrets.py`. Move `session_token`, `claude_login_file`, `NoLogin`, and what they need to `_login.py`. Move the two tests that keep a real login out of the test suite to `tests/test_live_scenarios_storing.py`.
2. In `_look.py`, delete `changed_by_removal` and `look_again`, and call `look` again. In `_attempt.py`, delete `_REBUILT` and its use in `pack`, and give `git_environment` and `git_objects` back to `GitData`, their only caller.
3. In `_runner.py`, delete the clean copy, the known secrets, and `.partial`. In `_cli.py`, delete the scanner and destination checks, and the search of a note.
4. Remove gitleaks and `xxd` from `ci.yml`.
5. Copy no fix or test from the deleted code into the parts below. Security run 008's findings are recorded as applied against this part's commit, each with the deleted file as its evidence.

### Part 2: Evidence

1. `_storage.py` is the only module in `live_scenarios/` that imports wfctl. The folder avoids wfctl because an import would test the checkout's code instead of the commit's. Storage isn't what's tested, and the runner already asks the checkout's wfctl where to save. The module imports only the names it needs from the `wfctl.core`, `wfctl.evidence`, and `wfctl.session` packages.
2. A project's runs go in `private_root() / ".live-scenarios" / project_name`. With `--start`, the runner opens that folder with `open_private_folder`. It then creates the run's folder with `SavedRun.create`, which still refuses one that exists. Finally, it opens the run's folder the same way and calls `record_checkout`. A refusal prints wfctl's message and hint, and no session starts. A printed plan names the folder and creates nothing.
3. The runner holds a lock on the run (`.lock` in its folder) until its last attempt is recorded. The system drops the lock when the runner dies. A recheck takes the same lock, so two programs never write one record.
4. The runner saves each file there as the session runs, as it did before this branch.
5. `digest(attempt)` follows `data-model.md`. The runner computes it once the last session and the first checks are done.
6. The session's home, with its login, stays in the temporary folder. The cleanup command deletes only that folder now, and still ends the session.
7. A recheck, a report, and a comparison unpack archives in a temporary folder inside the private folder, so a killed one leaves no copy anywhere else.

### Part 3: The record

1. `_record.py` lists each field with one rule. `written(run)` builds the record field by field from the runner's own values. A value from Claude Code, such as the model or a stop reason, is only ever compared with a list or a pattern. One tuple, `FROM_CLAUDE`, names each of those values, and the writer reads them through it.
2. A value that breaks its rule turns the attempt into `bad field` and its validated cost. The runner names the field and never the value. If a recheck finds the bad value, the record stays as it was.
3. `read(text)` applies the same rules, and refuses a field that isn't listed.
4. Names of variants and checks come from one list in `_record.py` that only grows. A test fails if a current name isn't on it, so a renamed check leaves its old name there. A reader that meets a name it doesn't know, such as one from another branch, leaves out that check, says how many it left out, and never shows that attempt as a pass. It doesn't print the name.
5. The record owns the history of what each check found. `steps/` adds only the quotes. If a step's file is gone, the result stays and the report says that its quote isn't there. A step's file that the record doesn't name is from a recheck that was cut off, and nothing reads it.
6. The runner writes the record when an attempt starts, when it ends, and after a recheck. It writes a temporary file and renames it. `data-model.md` says which fields are empty until an attempt ends.
7. If the record can't be written, the one on the disk stays as it was. The runner prints the attempt's cost, starts no later attempt, and exits with 2.
8. The model and the effort are checked before the first session, since a run with a wrong one couldn't be recorded.

### Part 4: Sending

1. `wfctl/evidence/_measure/_sync.py` gets two functions, and `_sync` uses both, so measurements and records can't be checked differently:
   1. `private_repo(repo_root, state_repos)` makes the checks that `_sync` makes today: the setting, Git's hook variables, and `_problem`. It returns the path, or None when nothing is named, and raises `MeasurementRepoRefused` with the reason. It sends nothing, so the plan's line comes from it.
   2. `send_private_files(repo_root, state_repos, offer, may_replace, subject)` calls `private_repo` and then `_publish.publish`. It returns the same `SyncResult` and never raises.
2. `_state_repos` moves from `wfctl/cli.py` to `wfctl.session` as `state_repos(repo_root, branch)`. The command line and the runner both call it, so the runner can't pass a shorter list.
3. The runner offers each run's `record.json` under `live-scenarios/<project>/<run>/`. It leaves out three kinds of run: one that another checkout marked, as measurements do, one whose lock is held, and one whose record `read` refuses. It says so for the last kind.
4. `may_replace` reads both copies. It allows it only if ours has every start and result in the private repository's copy, and every cost that's known there. A value that was empty or unknown there can be filled in.
5. The runner calls it after a run, once the lock is released, and after a recheck. It prints one line, as `contracts/cli.md` says.
6. `report` and `compare` look for a run here first, and then in the clone's files. They never fetch.

### Part 5: Labels

1. `_results.py` works out the label from the evidence and the digest. For evidence that matches, `report` and `compare` run today's checks and save nothing. Only `recheck` saves.
2. An attempt that never ended, or whose evidence is incomplete, is never judged. A recheck leaves it as it is.
3. `compare` follows the table in `design.md`. Changed evidence counts as missing. It finds the newest version of the checks that both records have, and uses each check's history up to the last result that version gave.
4. `compare` reads the setup from the records: the starting repository, the prompts, the allowed tools, the effort, the permission mode, and the model.
5. The summary in the spec folder loses its cost.

### Design records

`scenario-evidence-stays-local` replaces `scenario-secrets-removed-first`, and `scenario-results-from-evidence` replaces `scenario-results-kept-with-state`. `design/1432-clean-finished-attempt.md` is rejected.

### Order of the work

1. Part 1 first, so nobody maintains code that's about to go. The runner has no safe place for evidence until part 2, and no live scenario can run in between.
2. Parts 2 to 5 in order, each with its failing tests first.
3. The README, the release note, and nothing for #1490, which already has its own copy of the gitleaks rules.

## Risks

1. **A field that holds text by mistake.** This is the one way session text could sync. The test puts a made-up secret in every field Claude Code reports, and `_record.py` is short enough to review whole.
2. **A credential stays in local evidence.** The maintainer accepted this on 2026-12-31. The README explains it, and says that a killed report can leave an unpacked copy in the private folder.
3. **The maintainer names a public repository.** wfctl can't tell. `measurements-stay-private` accepts the same risk.
4. **The change to the measurement sync breaks measurements.** Its own tests have to pass unchanged.
5. **A real session may need a variable we removed.** Only the first live run shows this, and it needs its own approval.
6. **Losing the machine loses the evidence.** The README and the record say so.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records | This repository has no `.specify/memory/constitution.md` | A gate from another project would check rules this one doesn't have |
| A record beside `run.json` | `run.json` holds the text of a build error and a local path | Checking `run.json` before each send would have to recognize text, which is what failed |
| A change in `wfctl/evidence/` | The sync's checks are private to it | Copying them would be a second privacy check |
| A cleanup command in a separate process | `kill -9` leaves a login on the disk and a session running | Deleting leftovers at the next run could leave them for weeks |

## Open for the maintainer

Nothing is open. The maintainer answered these on 2026-12-31, in the Claude Code conversation:

1. **Both records:** accepted.
2. **Whether naming a repository establishes that it's private:** yes, as #1384 decided.
3. **Implementation:** approved for the tasks in `tasks.md`. It doesn't cover merging or a live scenario run.
4. **Reviews:** one review of this plan and the test plan before any code, and up to 2 more security rounds after it.

## Reassessment

### Delivery

This plan replaces the plan of 2026-12-30 as a redesign, after security run 008 met the maintainer's stop condition.

1. **What failed:** the first design assumed that a search could recognize every realistic secret in an agent's output. Eight security rounds showed that it can't.
2. **What was agreed:** no credential leaves the machine, and results can still be compared and checked again. The new design meets the first part by not sending text, so nothing has to be recognized.
3. **What's given up:** a backup of the evidence, and checking it on another machine.
4. **What would reopen this:** a field in the record that can hold a session's text, or a need to check evidence on more than one machine.

Choice: redesign, approved by the maintainer on 2026-12-31.

### PR-016

Findings: PR-016, PR-030, and PR-048. Each one named a place where session text can go and no test looked.

- Round: 005

1. **Outcome:** nothing a session wrote leaves the machine (AC2). `scenario-evidence-stays-local` binds it.
2. **What fails:** each fix added the place a reviewer named to a list written by hand. A place nobody named stays untested. `_look.py` shows it: a saved step has the check's quoted evidence, its lines to read, and its reason beside the result, and C2 listed none of them.
3. **What the fixes assumed:** that a person can list every place. The list grows with the code, so it can't be complete.
4. **Alternatives:** keep adding places, or test the way out and not the ways in. Only one function writes a file that syncs, so the second one is complete. A test that finds exactly one file in the private repository, with only listed fields in it, doesn't depend on where the text started. The places stay in the test as examples.
5. **Tests that change:** C2 checks what arrived, and C7 takes its fields from the code.

Choice: continue, with the check on what leaves.

### PR-005

Findings: PR-005, PR-037, and PR-066. Each one found a planning file that disagreed with a decision made after it was written.

- Round: 005

1. **Outcome:** a reader of any planning file sees the decisions in force.
2. **What fails:** one decision is written in several files, and an answer updates only some of them.
3. **What the fixes assumed:** that whoever records an answer finds every copy.
4. **Alternatives:** update every copy each time, or keep one. The maintainer's decisions now have one place, "Open for the maintainer" in this file, and `design.md` points to it.
5. **Tests that change:** none. A reader checks this one.

Choice: continue, with one copy.

### PR-026

Findings: PR-026, PR-035, and PR-039. The test plan's two tables named different cases for an obligation. All three are fixed.

- Round: 005

1. **Outcome:** each obligation's cases are the same in both tables.
2. **What failed:** a fix edited one table by hand and not the other.
3. **What the fixes assumed:** that the person who edits a row remembers the other table.
4. **Alternatives:** check by eye, or compare the tables with a script after each edit. The script costs nothing.
5. **Tests that change:** none. The comparison runs on `test-plan.md` after every edit.

Choice: continue, and compare the tables by script.

### PR-017

Findings: PR-017, PR-038, and PR-041. All three were about the search for secrets, which this plan deletes, so the redesign under Delivery settles the family.

- Round: 005

1. **Outcome:** no credential leaves the machine (AC2).
2. **What failed:** each round found another form of a secret that the search missed.
3. **What the fixes assumed:** that one more rule would complete the search.
4. **Alternatives:** keep adding rules, or send no text. The second one needs no search.
5. **Tests that change:** the search's tests go with its code. C2 and C7 check what leaves instead.

Choice: redesign, as Delivery says.
