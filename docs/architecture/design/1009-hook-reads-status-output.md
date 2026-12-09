---
status: proposed
governs: session-continuity
---

# The auto-continue hook reads the status output, not the pipeline code

## Context

The auto-continue Stop hook needs the next command, whether a person is needed,
and whether the pipeline moved since the last time it sent the agent back
(`stop-hook-continues-autonomous-run.md`). It runs at the end of every reply in
every Claude session in the repository, so it has to stay cheap when
auto-approve is off.

## Verified

- `wfctl status --json` finished in 0.35 seconds on this branch, which has no
  spec folder yet.
- `wfctl/session/_restart.py` imports only the standard library, `wfctl.core`
  and the event log reader, so `_entry.py` can run it on every reply without
  loading the CLI.
- `wfctl.evidence` loads `auto_approve` lazily from `._mode`, so reading the
  mode loads one small module.
- The orchestrate skill reads `next_command`, `attention` and `stall` from
  `wfctl status --json`.

## Assumed

- Status stays under 1 second on a branch with a full spec folder and review
  notes. If it doesn't, the hook adds that delay to every stop under
  auto-approve, and the in-process call becomes worth its cost.

## Direct baseline

The hook imports `build_report` and calls it in its own process, then reads the
same fields from the report object.

## Decision

The hook reads the mode first, through `wfctl.evidence`, and returns at once
when auto-approve is off. With it on, it runs `wfctl status --json` and reads
`next_command`, `attention` and `steps` from the output. If the command fails or
prints something it can't parse, the hook lets the agent stop.

Each time it sends the agent back, the hook writes an `auto-continue` event with
the session id and a digest of `current`, `next_command`, and each step's and
sub-step's name and state. The digest also includes each step's `progress`, a
count the step raises while it stays in progress: done tasks for `implement`,
finished review runs for `review`, and finished plan reviews for `plan`. When
the 3 newest sends for the session carry the same digest, the hook lets the
agent stop and says the pipeline didn't move.

The digest leaves out each step's reason, remedy, and annotation. These are
written for a person, and some of them change without the run moving. For
example, a failed verify names its commit in the reason, so a run that commits a
fix and fails verify again would otherwise restart the count every time and
never stop.

## Diagram

```
          baseline                             decision

stable    status --json output (versioned)     status --json output (versioned)
                                                      ▲ reads
═══════════ evidence: pipeline │ session: hook ═══════╪═══════════════════
                                                      │
volatile  build_report, _pipeline internals    auto-continue hook
                ▲ calls                               ──writes/reads──► event log
          auto-continue hook
          ──writes/reads──► event log
```

The two graphs differ by one dependency. In the baseline the hook depends on
`build_report` and the report object's fields, which change with the pipeline's
internals. In the decision it depends on the versioned output the orchestrate
skill already reads, so an internal refactor of the pipeline touches no arrow
from the hook.

## Considered

- **Call `build_report` in process.** This is the baseline, and it's equally
  sound and somewhat faster. We chose the output instead because the hook then
  reads what the orchestrate skill reads, so a change to the payload is checked
  against both of its consumers, and the import rules between the session and
  evidence packages stay as they are.
- **Use the stall check's artifact digest for progress.** The stall check counts
  runs of `wfctl resume`, and an agent that stops early may never run it. So the
  hook keeps its own count of sends, and compares the status fields it already
  read.

## Consequences

Every stop under auto-approve costs one `wfctl status` run. A step that takes
many turns, such as implement or review, still shows progress, because
finishing a task or a review run raises the step's `progress`. The payload gains
the `steps[].progress` field for this, in the same version bump as the
`approval` kind.

## Verification

A test runs the hook with the mode off and checks it starts no process. A second
test sends the agent back 3 times against an unchanged status and checks the
fourth stop is let through with the no-progress message. A timing check on a
branch with a full spec folder confirms the 1-second assumption.

## Log

- 2026-12-08  proposed  — #1009 level 3: how the hook reads whether a stop is allowed
