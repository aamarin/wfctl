# Live scenario evidence stays private, and only fixed results sync (#1432)

Contexts: design-method, session-continuity, evidence-and-derivation

The maintainer can measure whether wfctl's instructions work, compare changes over time, investigate a failure, and judge old evidence again after a check is fixed, without paying for the scenarios twice. Nothing a session wrote leaves the machine that ran it.

The maintainer approved this design on 2026-12-31, with one change: a record syncs only through the private repository protection from #1384. It replaces the design of 2026-12-29, which removed secrets from the evidence and then synced it. Accepting the records, implementation, review rounds, the PR, the merge, and live runs each need their own yes.

## Problem Statement

A test session gets only the variables it needs. Its full evidence stays on the machine that ran it, readable only by the maintainer's account. What syncs is a record that can't hold a session's text, and it goes only where measurements already go.

## Why the design changed

The first design made a search for secrets the only step between a session and a push. After 8 security rounds, the search still missed realistic text. The maintainer's stop condition of 2026-12-31 ended the fixes and asked for a different storage design.

## Where things go

| | Folder | Leaves the machine |
| --- | --- | --- |
| Full evidence | `$XDG_STATE_HOME/wfctl-private/.live-scenarios/<project>/<run>/` | No |
| Run record | `record.json` in that folder | Only to the private repository |
| Copy of the record | `live-scenarios/<project>/<run>/record.json` in the private repository | It's the copy that syncs |
| Summary | `live-scenarios.md` in the branch's spec folder | Yes, and it's public. It has no cost |

The state folder gets nothing. Every branch and session of the project shares the private folder, and it isn't in a worktree.

wfctl's `open_private_folder` function already opens that folder. It lets only the user's account read it, and it refuses one that's inside the state repository, that a link leads out of, or that a repository could commit. The runner calls it before the first session, so a run with nowhere safe to write costs nothing.

The evidence sits beside the projects' private folders and not inside one. The measurement sync searches a project's private folder for any folder called `measurement`, at any depth. In a trial, it found one planted inside evidence there, and it didn't find one in the location above.

## How a record syncs

`wfctl measurement-repo` already names a private repository, and #1384's sync already sends measurements there. The runner uses the same setting and the same code:

1. After a run or a recheck, the runner asks the sync to send the project's records.
2. The sync refuses the repository if it's the state repository, the spec store, or the code repository, if it shares a remote or a commit with one, or if Git tracks the file the setting is in. It checks this on every send.
3. If the repository passes, the sync commits the records on the remote's latest version and pushes that commit.
4. If no repository is named, or the sync refuses or fails, the record stays on this machine. The runner says which one happened. The run still counts, and its exit code doesn't change.

The next run or recheck sends anything that's missing, except a run that's still going. The sync doesn't replace a copy that has results this machine doesn't.

wfctl can't tell whether a repository is private on every Git host. Naming it is the maintainer's statement that it is, as `measurements-stay-private.md` says. The runner adds no check of its own.

To read a record from another machine, the maintainer runs `git pull` in the clone. `report` and `compare` then read it from there, and check every field by the same rules as when it was written.

## Recorded and checked again

`docs/architecture/scenario-results-from-evidence.md` has the three labels and the rules for comparing. The digest covers the files a session left. It leaves out the checks' quotes and the recommendations, since a recheck adds to those. The record holds what each check found, so no result depends on them.

| Evidence on this machine | Checks | What compare does |
| --- | --- | --- |
| Both runs | Any | Runs today's checks on both, and compares the counts |
| One or neither | Both runs have results from the same version | Compares those results, and labels them recorded |
| One or neither | No version in common | Shows each run's results, compares nothing, and names the run to recheck |

Changed evidence counts as missing here.

## Keeping and losing evidence

1. Nothing deletes evidence. #1190's seven transcripts took 5.3 MB. An attempt also has archives, and we haven't measured a full one.
2. The maintainer can delete a run's evidence at any time by deleting its attempts' folders (using `rm -r <run>/*/`). The record stays, with the mark that lets it be sent, and its results then read as recorded.
3. If the machine is lost, so is the evidence. The results and costs survive only if their record was sent.
4. There's no backup of the evidence. If the maintainer copies the folder to another machine by hand, the digest makes it usable there.
5. A baseline worth keeping should be checked again before its machine is retired.

## Credentials in local evidence

Evidence is kept as the session left it, with nothing removed. Any program that runs under the maintainer's account can read a credential in it. These limit the harm:

1. A session gets a short list of variables, an empty home folder, and the short-lived Claude login. This is built already.
2. No other account can read the folder. A credential the agent opened by its full path was already in a file the maintainer's account can read.
3. The plan warns if `CLAUDE_CODE_OAUTH_TOKEN` is set, since that login has no known end and could stay in the evidence.
4. The README says to replace a credential that shows up, and not to paste evidence into an issue or a handoff.

The files aren't encrypted. A report quotes evidence, as today, so an agent that runs one has those quotes in its own transcript. #866 and #1490 cover where that text can go next.

## What is removed

| Part | Lines today | After |
| --- | --- | --- |
| `_cleaning.py`: opens, cleans, and verifies every file | 631 | 0 |
| `_secrets.py`: finds secrets and runs gitleaks | 518 | About 40, in `_login.py`, for the session's login |
| `_destination.py`: asks GitHub whether the state repository is private | 115 | 0 |
| `gitleaks.toml` | 19 | 0 |
| Tests for these | About 2,200 | 0 |

These go too:

1. The comparison of raw and clean results, and the rule that a later look can't settle a check a removal changed.
2. The search of a recommendation's note.
3. The list of files a program can make again, so an archive keeps compiled Python and Git's caches.
4. Four of the seven reasons an attempt isn't stored: a secret in history, a failed search, a secret that was left, and output that can't be searched.
5. gitleaks and `xxd` in CI, and gitleaks from the list of programs a run needs.

These stay: the list of variables, the empty home, the short-lived login, the cleanup after a killed runner, and the cost of a run that died.

The new code is the record's writer and reader, the folder, the lock, the digest, the labels, and two functions that let the existing sync check a repository and send a record. My estimate is 400 to 500 lines of production code and 700 to 850 lines of tests.

## The outstanding findings

Security run 008 left six findings, and each one is about code or README text that this design removes. They're closed when that code is deleted, and not before. The replacement carries over none of their fixes or tests.

The details are in the private review reports. One risk behind them doesn't disappear. It becomes an accepted one: a credential can stay in the local evidence, and it no longer leaves the machine.

## What's still unknown

`plan.md` § Open for the maintainer has the maintainer's decisions. Two facts are still unknown:

1. We haven't measured the size of a full attempt's evidence.
2. No test shows that a real session works with the short list of variables and the empty home. Only a live run can.

## Out of scope

- A sync service, a backup, encryption, a credential scanner, or a way to move evidence between machines.
- Secrets that other programs write to the state folder (#1490). Neither issue needs the other.
- Secrets that agents print outside live scenarios (#866), and saved conversations (#1404).
- Recording the maintainer's decision on a pending review.

## Software design decisions

- `docs/architecture/design/1432-clean-finished-attempt.md` is rejected, since nothing is cleaned.
- The replacement needs no new record at this level. It reuses the private folder and the sync that measurements have.
- `docs/architecture/design/1245-checks-read-saved-attempts.md` now lets one module import wfctl, for storage only.
