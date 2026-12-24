# Implementation Plan: One verify at a time in a worktree

**Branch**: `1370-one-verify-per-worktree` | **Date**: 2026-12-23 | **Spec**: `spec.md`
**Input**: Feature specification from `/home/pfms/wfctl-specs/1370-one-verify-per-worktree/spec.md`

## Summary

`wfctl verify` takes a lock in the worktree's own git folder before it runs a command list, and refuses if the lock is held. The commands inherit the lock, so it stays held if `wfctl` is killed while they run. The lock reuses `RunLock`, which `wfctl fault run` already uses. The `/end-session restart` instructions change so that the handoff never calls a background verify lost.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: standard library only (`fcntl`, `subprocess`). No new dependency.
**Storage**: one lock file, `wfctl-verify.lock`, in the folder `git rev-parse --absolute-git-dir` prints
**Testing**: `pytest`, with integration tests that start and kill real `wfctl verify` processes
**Target Platform**: Linux and macOS. Without `fcntl`, verify warns and runs.
**Project Type**: CLI
**Performance Goals**: a refusal returns within a second or so, since it never waits for the first run
**Constraints**: one check in `wfctl verify`, its messages, and the handoff wording. No version bump. #682 and #1346 stay separate.
**Scale/Scope**: about 100 lines of production code, one skill paragraph, and one test file

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no constitution, so the gates below come from `AGENTS.md` and `docs/architecture/testing-policy.md`.

- [x] Validation plan exists: `test-plan.md` names the cases. `uv run wfctl verify` runs the suite, `ruff`, `mypy`, the release note check, and the import check.
- [x] Complexity is justified: the lock class, its details format, and the process start-time check already exist. The change adds no module, dependency, or setting.
- [x] Ownership is stated: wfctl tells whether a verify is still running, because the operating system frees the lock when every process holding it has ended. The agent can't, since a restarted session has no list of the last session's commands.
- [x] A failing test is committed before the code that makes it pass.
- [x] Imports stay inside one context: `_verify.py` and `evidence/_fault_copy.py` are both in `evidence-and-derivation`.
- [x] The changed skill is installed and exercised, not only tested.

Re-checked after Phase 1: every gate still passes.

## Design

### Taking the lock

`_run_and_record` in `wfctl/_verify.py` is the only place that runs the commands, so the lock goes there. Configuration problems are still reported before it, as today.

1. Read the commit, as today.
2. Find the git folder and try the lock once, without waiting.
3. If the lock is free, empty the file, write the details in `data-model.md`, and run the commands.
4. If the lock is held, print a refusal from `contracts/messages.md` and return 1. Nothing has been written at that point.
5. If the lock can't be used, print the warning and run the commands without it.

Failing to write the details doesn't stop the run or free the lock. The file was emptied first, so a killed run's details can't describe this run, and a second verify prints the message without a commit and time.

### Telling "held" from "unusable"

Python's error for a held lock is a kind of `OSError`, and so is every error that means the lock can't be used. `RunLock.acquire` turns a held lock into `Busy`. It then reads the details, and today an error from that read escapes as a plain `OSError`. This change makes `acquire` raise `Busy(None)` in that case. `_verify.py` then refuses on `Busy` and warns only on an `OSError`, a missing `fcntl`, or a missing git folder.

### Keeping the lock while the commands run

`run_verification` passes the lock's descriptor to each command (`pass_fds`). If `wfctl` dies, the command still holds the lock.

Freeing the lock depends on how the run ends:

1. **The run ends normally.** wfctl clears the details and unlocks explicitly, which frees the lock even if a leftover background process inherited it.
2. **The run is interrupted, such as by Ctrl-C.** wfctl only closes its own descriptor. If a command survived, the lock stays held until that command ends.
3. **wfctl is killed.** The operating system closes the descriptor, with the same result as 2.

`RunLock.release` gets a keyword argument for the explicit unlock. Its default stays as it is, so `wfctl fault run` doesn't change.

### Choosing the message

The details hold wfctl's process ID and that process's start time. If the process is gone, or another process now has its ID, the run was stopped. This only picks the message. The lock alone decides whether to refuse.

A run can finish between the failed lock attempt and the process check, and it would then look stopped. Before printing the stopped message, wfctl waits a tenth of a second and tries the lock once more. If the lock is free, the verify runs. If it's still held, wfctl uses the details it read the second time.

If the details are missing, damaged, or the wrong type, wfctl prints the message without a commit and time.

### The handoff wording

The `restart` section of `wfctl/agents/skills/end-session/SKILL.md` gets the paragraph in `contracts/messages.md`, under its step 4 bullet. No other skill or command changes.

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/1370-one-verify-per-worktree/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/messages.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/
├── _verify.py                          # take the lock, refuse or warn, pass it to the commands
├── evidence/_fault_copy.py             # RunLock: explicit unlock, Busy when the details can't be read
└── agents/skills/end-session/SKILL.md  # restart wording
docs/reference.md                       # one paragraph on the refusal
changes/1370.change.md                  # release note
tests/
├── test_verify_lock.py                 # new
└── test_handoff_records_work_in_flight.py
```

**Structure Decision**: The code stays in the two modules that already own running verify and holding a lock. Moving `RunLock` to its own module isn't needed for this change.

## Order of work

1. Commit the failing lock tests, then the lock.
2. Commit the failing wording test, then the skill change.
3. Add the reference paragraph and the release note.
4. Run the deliberately wrong locks from `test-plan.md` with `wfctl fault run`.
5. Install the skills and run the real restart exercise in `quickstart.md`. The session runs with this branch's `.venv/bin` first on `PATH`, because the shipped commands run bare `wfctl` and the installed copy doesn't have the lock. The shared install isn't changed.

## Risks

1. **An agent reads the refusal as a failed check.** `full-verify.md` treats a nonzero exit as a failure. The restart exercise tests this by running `/full-verify` in the new session while the first run is still going. If the message isn't enough, the maintainer decides whether to change that file.
2. **A killed run leaves a background service that never stops.** Every verify in that worktree is then refused until someone stops the service. The accepted record allows this, and the message says to stop what is still running.
3. **Existing tests run verify in folders that aren't git repositories.** Those runs now print the warning. A test that compares the exact output would need the warning added.

## Architecture views

`wfctl arch context` lists the component views for both contexts as missing, and the system context and container views as stale. They were in that state before this branch, and this change moves no component, so it doesn't draw them.

## Complexity Tracking

No violations.
