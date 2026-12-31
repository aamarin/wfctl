# Implementation Plan: Live scenario evidence stays private, and only fixed results sync

**Branch**: `1432-scenario-secrets` | **Date**: 2026-12-31 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the proposed records `scenario-evidence-stays-local` and `scenario-results-from-evidence`

## Summary

The live scenario runner stops cleaning evidence. It writes each attempt straight into wfctl's private folder and leaves it there. Beside it, the runner writes a record with fixed fields, and the measurement sync sends only that record to the private repository the maintainer named.

The work has five parts, in the order they're built:

1. **Remove the cleaning.** Delete the search, the cleaning, the state repository's privacy check, and their tests.
2. **Keep evidence here.** Write each attempt in the private folder, and compute its digest.
3. **Write the record.** One function checks each field and writes `record.json`.
4. **Send the record.** The measurement sync gets one function that sends files other than measurements, after the same checks.
5. **Label results.** Reports and comparisons say what was checked again and what was only recorded.

No code starts until the maintainer accepts both records and approves implementation. No live scenario runs until all five parts are merged and the maintainer approves a run.

## Technical Context

**Language/Version**: Python 3.11 and 3.13, as CI runs
**Primary Dependencies**: The standard library, `wfctl.core` for the private folder, and `wfctl.evidence` for the sync. The programs a run needs are `strace`, `git`, `ps`, and `pkill`. gitleaks is no longer one
**Storage**: Files. Evidence and records are in the private folder, and a copy of each record is in the private repository
**Testing**: `pytest` with a stand-in `claude` and Claude login, a local bare repository as the private one, and the real `git` and `strace`. No test starts an agent session or uses the network
**Target Platform**: Linux, as the runner already requires
**Project Type**: A developer tool in `live_scenarios/`, which the wheel leaves out, and one function in `wfctl/evidence/`
**Performance Goals**: None. Nothing is searched, and the digest reads each file once
**Constraints**: No message shows a value that broke its rule. Made-up secrets are built at run time
**Scale/Scope**: One maintainer, 12 scenarios, and 258 saved examples

## Constitution Check

_GATE: Must pass before implementation._

This repository has no constitution. These gates come from `AGENTS.md` and the accepted records, as Complexity Tracking notes.

- [x] Validation plan exists: `uv run wfctl verify`, and `test-plan.md` names each test.
- [x] Complexity is justified: the change removes about 1,250 lines of production code and adds 300 to 400.
- [x] Ownership is stated: the table below names who computes each value.
- [ ] The threat model is accepted before the code (`security-change-needs-threat-model`). `scenario-evidence-stays-local` waits for the maintainer.
- [x] A failing test is committed before the code that makes it pass (`testing-policy`). Deleting code and its tests needs none.
- [x] The change ships nothing a wfctl user notices, so its release note stays `changes/1432.none.md`, with new text.
- [x] No import between wfctl's contexts changes. The new function stays in `evidence`, and `live_scenarios/` isn't a context.

### Ownership

| Value | Computed by | Why nothing else can |
| --- | --- | --- |
| Whether a value belongs in the record | `_record.py`, from the rules in `data-model.md` | The agent under test wrote what's being kept out |
| Whether a folder is safe for evidence | `open_private_folder` in `wfctl.core` | It already decides this for reviews and measurements |
| Whether a repository can hold a record | `_problem` in the measurement sync, once the maintainer named it | A second check could disagree with it |
| Whether evidence changed | `_evidence.py`, from the digest in the record | The evidence can't vouch for itself |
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
├── _evidence.py                # new: the private folder, the digest, and the labels' first half
├── _attempt.py                 # archives keep every file again
├── _look.py                    # loses the comparison of raw and clean results
├── _results.py                 # labels, and a comparison from records
├── _runner.py                  # writes evidence in place, and the record after each attempt
├── _cli.py                     # the plan's new lines, and the send
└── README.md
wfctl/evidence/_measure/_sync.py    # one new function, over the checks it already makes
tests/
├── test_live_scenarios_secrets.py, test_live_scenarios_cleaning.py    # deleted
├── test_live_scenarios_storing.py      # keeps the sessions, kills, logins, and costs
├── test_live_scenarios_record.py       # new: parts 2, 3, and 5
├── test_live_scenarios_sending.py      # new: part 4 for the runner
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

1. `_evidence.folder(run)` gives `private_root() / ".live-scenarios" / project_name / run`, and calls `open_private_folder` and `record_checkout` before the first session. A refusal prints wfctl's message and hint, and no session starts.
2. The runner saves each file there as the session runs, as it did before this branch.
3. `digest(attempt)` follows `data-model.md`. The runner computes it once the last session and the first checks are done.
4. The session's home, with its login, stays in the temporary folder. The cleanup command deletes only that folder now, and still ends the session.

### Part 3: The record

1. `_record.py` lists each field with one rule. `written(run)` builds the record field by field from the runner's own values. A value from Claude Code, such as the model or a stop reason, is only ever compared with a list or a pattern.
2. A value that breaks its rule turns the attempt into `bad field` and its validated cost. The runner names the field and never the value.
3. `read(text)` applies the same rules, and refuses a field that isn't listed.
4. The runner writes the record when an attempt starts, when it ends, and after a recheck. It writes a temporary file and renames it.

### Part 4: Sending

1. `wfctl/evidence/_measure/_sync.py` gets `send_beside_measurements(repo_root, state_repos, offer, may_replace, subject)`. It holds the checks that `_sync` makes today: the setting, Git's hook variables, and `_problem`. `_sync` calls it too, so measurements and records can't be checked differently. It returns the same `SyncResult` and never raises.
2. The runner offers each run's `record.json` under `live-scenarios/<project>/<run>/`. It offers only runs that this checkout alone marked, as measurements do.
3. `may_replace` reads both copies, and allows it only if every start, result, and cost in the private repository's copy is also in ours.
4. The runner calls it after a run and after a recheck, and prints one line, as `contracts/cli.md` says.
5. `report` and `compare` look for a run here first, and then in the clone's files. They never fetch.

### Part 5: Labels

1. `_results.py` works out the label from the evidence and the digest. For evidence that matches, it runs today's checks, and saves nothing unless the command is `recheck`.
2. `compare` follows the table in `design.md`. It finds the newest version of the checks that both records have.
3. The summary in the spec folder loses its cost.

### Design records

`scenario-evidence-stays-local` replaces `scenario-secrets-removed-first`, and `scenario-results-from-evidence` replaces `scenario-results-kept-with-state`. `design/1432-clean-finished-attempt.md` is rejected.

### Order of the work

1. Part 1 first, so nobody maintains code that's about to go. The runner has no safe place for evidence until part 2, and no live scenario can run in between.
2. Parts 2 to 5 in order, each with its failing tests first.
3. The README, the release note, and nothing for #1490, which already has its own copy of the gitleaks rules.

## Risks

1. **A field that holds text by mistake.** This is the one way session text could sync. The test puts a made-up secret in every field Claude Code reports, and `_record.py` is short enough to review whole.
2. **A credential stays in local evidence.** The maintainer accepted this on 2026-12-31. The README explains it.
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

1. Accept both records.
2. Approve implementation, and the review rounds it needs. All 8 security rounds are used.

## Reassessment

### Delivery

This plan replaces the plan of 2026-12-30 as a redesign, after security run 008 met the maintainer's stop condition.

1. **What failed:** the first design assumed that a search could recognize every realistic secret in an agent's output. Eight security rounds showed that it can't.
2. **What was agreed:** no credential leaves the machine, and results can still be compared and checked again. The new design meets the first part by not sending text, so nothing has to be recognized.
3. **What's given up:** a backup of the evidence, and checking it on another machine.
4. **What would reopen this:** a field in the record that can hold a session's text, or a need to check evidence on more than one machine.

Choice: redesign, approved by the maintainer on 2026-12-31.
