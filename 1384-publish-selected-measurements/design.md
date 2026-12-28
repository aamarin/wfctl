# Measurements stay private by default

Contexts: evidence-and-derivation, session-continuity

Issue: #1384. Mode: auto-approve. The maintainer set the direction on 2026-12-28.

## Problem Statement

wfctl measures every branch when its worktree is removed, and the measurement is still there afterward without anyone else being able to read it.

## Recommended Direction

wfctl saves every measurement in its private folder on the machine, before the worktree goes away. If the user has named a private repository, wfctl then pushes a copy there. A push that fails never blocks a removal, and a local save that fails always does.

wfctl never publishes a measurement. The spec store and the state store both leave measurements out.

The `measure` label stays, because measuring during the work saves usage from agent logs that can be deleted before the removal. It says nothing about publication.

## Behavior

The wording is provisional. The plan settles it.

1. Saved, and no private repository set: `✓ measured 41-x, saved on this machine`
2. Saved and pushed: `✓ measured 41-x, saved and sent to the private repository`
3. Saved, and the push failed: `⚠ measured 41-x, saved on this machine but not sent (<reason>). Run \`wfctl store measurements\` to send it`. The removal goes ahead.
4. Not saved: `✗ removal stopped: couldn't save the measurement for 41-x (<reason>)`, followed by the command to try again and the commands that remove the worktree anyway.
5. `wfctl store specs` with a measurement in the spec folder: `ℹ left out 3 measurement files, which stay private`. The rest is stored.
6. `wfctl store specs` with a measurement in an unpushed commit: `✗ not pushed: commit <sha> holds a measurement`.
7. `wfctl store measurements` with nothing new: `✓ every measurement is already in the private repository`.
8. `wfctl store measurements` with no repository set: `ℹ no private repository set, so measurements stay on this machine`, and the command that sets one.

Whether GitHub or the label can be read changes none of these, since neither one decides where a measurement goes.

## Boundaries and Ownership

- The maintainer decides whether a measurement becomes public. No file or label records that consent, so wfctl can't work it out.
- wfctl decides where a measurement is written, before it writes it.
- The user decides which repository is private. wfctl can't tell that for every Git host.
- wfctl confirms the local copy before a removal goes ahead.

Records, both proposed and waiting for the maintainer:

1. `docs/architecture/measurements-stay-private.md` replaces `measurement-evidence-kept-with-specs`.
2. `docs/architecture/removal-preserves-measurement.md` replaces `removal-hook-measures-branch`.

The issue asked for amendments. Both decisions changed, and a changed decision is a new record, so these replace the old ones instead.

## Software design decisions

- docs/architecture/design/1384-private-sync-reuses-spec-store.md — the private sync calls the spec store's commit and push instead of copying them

## Existing readers and writers

1. `collect` writes all three files, and moves to the private folder. Its first run there starts from the records in the spec folder.
2. The review cost estimate reads `measurement.json`, from the private folder first and then the spec folder. The live scenario that writes one to the spec folder keeps working, so #1245's files don't change.
3. `wfctl measure` prints the private folder's path, which is where a retrospective reads from.
4. `unstored` skips measurement files, or a leftover one would keep the `store-specs` step open.
5. `wfctl cleanup` checks the local copy instead of the spec store.
6. The removal hook also measures when the spec folder is inside the worktree.

## Reconciled with earlier issues

1. #1062 set measuring as opt-in, and #1143 kept it. Automatic measuring during the work still needs the label. Measuring at removal doesn't.
2. #1143 left visibility to each repository. Measurements are now private in every repository, whatever its spec store.
3. #1062's second retrospective is due 2027-01-09. It reads new measurements from the private folder and older ones from the spec store.

## Key Assumptions to Validate

- [ ] The private folder accepts a `measurement/` folder beside `reviews/` without the review code reading it as a report. Verified by a test.
- [ ] One shared `measurements/` folder in the private repository causes no conflicts between branches. Verified by a test with two branches.

## MVP Scope

In: the private folder, the optional private repository and its setting, the `wfctl store measurements` command, the two removal paths, the spec store's refusal, and the reader fallback.

Out: everything below.

## Not Doing (and Why)

- A publish command. Nobody has needed one, and a person can copy the file.
- Removing measurements that are already public. The maintainer keeps that separate.
- New labels, a telemetry service, or a new pipeline step.
- Moving old measurements into the private repository. They can still be read where they are.
- Checking whether the private repository is private. The user names it, and the check would work on one Git host only.

## Open Questions

None block the spec. The maintainer still has to accept the two records.
