Measurements stay private by default

## Goal

wfctl measures every branch when its worktree is removed, and keeps the measurement private unless the maintainer explicitly publishes it.

## Context

When a worktree is removed, `wfctl hook worktree-remove` measures the branch and pushes the result with its spec folder. It does this whether or not the issue has the `measure` label. `wfctl cleanup` does the same for every worktree it removes. If the spec store is public, as this repository's `specs-trunk` is, the push publishes the time of every prompt the user sent and how long the agent waited for each one. Git history keeps those times.

#1062 says measurement is off by default, and #1143 says "Collection stays opt-in, selected as #1062 decided". #1287 later asked for a final measurement on removal, so that the evidence isn't lost with the worktree. The record it added, `removal-hook-measures-branch`, doesn't mention the opt-in rule. The agent accepted that record under auto-approve, with no person asked.

## Visualization

```mermaid
flowchart TD
    A["Worktree is being removed"] --> B["wfctl measures the branch"]
    B --> C{"Saved on this machine, outside the worktree?"}
    C -- no --> D["Worktree stays, with recovery steps"]
    C -- yes --> E["Removal goes ahead"]
    E --> F{"Private repository configured?"}
    F -- yes --> G["Copy sent there, or sent later if the push fails"]
    F -- no --> H["Stays on this machine"]
```

## Scope

Covers:

- Removal through `workmux remove` and through `wfctl cleanup`.
- Every path that stores or syncs files, including `wfctl store specs` and `wfctl store state`.
- An optional private repository for lasting copies, set on each machine.
- Commands that read a measurement, which have to find a private one.

Doesn't cover:

- Measurements already pushed. Deleting them from Git history is a separate decision.
- What a measurement contains.
- A command that publishes a measurement.

#1062's second retrospective, due 2027-01-09, reads these measurements, so a private one has to stay readable on the machine that made it.

## Decisions and constraints

Decided by the maintainer on 2026-12-28, replacing the 2026-12-24 decision to publish selected measurements:

1. Measurements are private by default. Only the maintainer's explicit authorization makes one public.
2. The `measure` label doesn't authorize publication. It still turns on measuring during the work, which saves usage from agent logs that can be deleted before the removal.
3. Lasting copies go to a private repository the user configures. The setting is optional, stays on the machine, and isn't tied to one repository.
4. If the push to the private repository fails, the local copy is enough for the removal to go ahead. A later sync sends it without duplicates. Nothing falls back to public storage.
5. If the local copy can't be saved, the worktree stays, and wfctl explains how to recover.

Verified: removal measures with or without the label (`_measure_at_removal` in `wfctl/cli.py` at 7d0263db, 2026-12-28).
Verified: `wfctl cleanup` keeps a worktree when its measurement didn't reach the spec store (`wfctl/cli.py` at 7d0263db, 2026-12-28). That check has to use the local copy instead.
Verified: wfctl already keeps review reports in a private folder outside every repository (`review-reports-stay-local`, 2026-12-28).

The change reuses existing storage and sync. It adds no publication subsystem, telemetry service, label, or workflow gate. Both decisions in the current records changed, so two new records replace them, and the maintainer accepts those, not the agent.

## Acceptance criteria

- [ ] Removing a worktree pushes no measurement to the spec store, the state repository, or the code repository, with or without the `measure` label. Verified by a test for `workmux remove`'s hook and one for `wfctl cleanup`.
- [ ] After the removal, the measurement is readable on the machine, outside the worktree. Verified by a test for each path.
- [ ] `wfctl store specs` leaves out a measurement in the spec folder and says so, and doesn't push a commit that already holds one. Verified by a test for each case.
- [ ] With a private repository configured, a removal sends the measurement there. With none configured, it stays on the machine and nothing fails. Verified by a test for each case.
- [ ] When the private push fails, the removal goes ahead and wfctl reports the failure. A later sync sends the measurement once, and running it again adds nothing. Verified by a test.
- [ ] When the local copy can't be saved, the worktree stays and the output gives the recovery options. Verified by a test for each removal path.
- [ ] The private repository setting isn't in any tracked file, and wfctl refuses a setting that points to the spec store or the code repository. Verified by a test.
- [ ] `wfctl measure` and the review cost estimate read a private measurement, and still read an older one from the spec folder. Verified by a test.
- [ ] Both new records state these rules, and the maintainer accepted them. Verified by `wfctl arch context`.

## References

- #1062: the pilot that made measuring opt-in.
- #1143: `wfctl measure` and its opt-in collection.
- #1287: the request to measure on removal.

