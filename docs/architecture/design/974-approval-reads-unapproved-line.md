---
status: accepted
governs: evidence-and-derivation
---

# Pre-open asks a person only when the script says unapproved

## Context

If the approval script fails while it reads the approval notes, pre-open asks
the user to approve the branch's additions instead of reporting the failure.
The user may be asked about additions a person already approved, and the git
error or traceback that caused it is never shown (#974). Nothing unapproved
can merge either way, because the required `review` check runs the same
approval check on the PR and fails until a person approves. Pre-open only
decides whether the PR opens. An error stops it, and so does an unapproved
answer in an attended run. Under auto-approve, the unapproved answer goes into
the PR body and the PR opens.

The `810-import-check-existing-flags.md` record runs the approval check in two
passes:

1. The `--json` pass lists the additions without reading the notes. Any
   failure there is an error.
2. If it lists some, the plain pass says whether a person approved them.
   Pre-open treats exit 1 with output as "nobody has", and exit 1 with no
   output as a crash.

That reading assumed the plain pass prints nothing before it fails. It doesn't
hold. The script prints its `merge base` line first and reads the notes after
it, so a failure in that read exits 1 with output too.

The 810 record considered matching the script's unapproved line and rejected
it, because the trunk's copy could reword the line in a change pre-open never
sees. This record takes that option, and a test against the real script covers
the rewording risk.

## Verified

- `.github/scripts/check_imports.py`, `approval_check`: prints
  `merge base <sha>`, then calls `approved(merge_base, wanted)`, which runs
  `git for-each-ref` and `git log --notes=refs/notes/wfctl-review`. A
  `GitError` there prints `✗ <error>` and returns 1. Any other exception exits
  1 with a traceback on stderr.
- The same function's unapproved path prints a line starting
  `✗ This branch adds `, then the additions, and returns 1. No other line in
  the script starts that way.
- Every path above exits 0 or 1, and `argparse` exits 2. No exit code means
  "unapproved" alone.
- The script's `_git` captures git's stderr and raises with it, so the
  script's own stderr carries only what Python writes, such as a traceback.

## Assumed

- The trunk's copy keeps `✗ This branch adds ` at the start of its unapproved
  line. If a later change rewords it, every widening reads as an error rather
  than a pass. A test runs this repository's script on a widening and expects
  the person problem, so a rewording here fails the suite in the same PR.
- A Python warning on stderr during an unapproved run reads as an error. That
  costs one rerun, not a missed approval.

## Direct baseline

Keep the 810 reading: exit 1 with anything on stdout is unapproved, and exit 1
with nothing on stdout is a crash.

## Decision

The plain pass reads as unapproved only when all three hold:

1. It exits 1.
2. It prints nothing on stderr.
3. A line on stdout starts with `✗ This branch adds `.

Every other exit 1 is an error carrying what the script printed. Exit 0 still
means approved, and any other exit code is still an error. The marker is one
constant in `wfctl/evidence/_import_check.py`, beside the script's path.

## Diagram

```
          baseline                            decision

  ┌────────────────────┐              ┌────────────────────┐
  │ import_approval    │              │ import_approval    │
  │ exit 1 + stdout    │              │ exit 1 + marker    │
  │   → person         │              │   + no stderr      │
  │ exit 1, no stdout  │              │   → person         │
  │   → error          │              │ other exit 1       │
  └─────────┬──────────┘              │   → error          │
            │ runs                    └─────────┬──────────┘
            ▼                                   │ runs, reads one
  ┌────────────────────┐                        │ line it prints (new)
  │ trunk's copy       │              ┌─────────▼──────────┐
  │ unchanged          │              │ trunk's copy       │
  └────────────────────┘              │ unchanged          │
                                      └────────────────────┘
════ trusted file: a change waits for approve-imports ═════════════
```

Both graphs keep the script above the trusted-file line, unchanged. The
decision adds one dependency, on the start of one line the script prints. In
return, any new way for the script to fail after `merge base` is an error
without a change to pre-open. A rewording of that line is the one change the
decision doesn't absorb, and the real-script test catches it.

## Considered

- A separate exit code for "unapproved" in `check_imports.py`. It's the cleaner
  signal, and the right one if the script changes for another reason. We didn't
  choose it now because the script is a trusted file, so the change waits for
  `wfctl arch approve-imports`. Pre-open also runs the trunk's copy, so it
  couldn't rely on the new code until a first PR changing the script merged.
- wfctl reads the approval notes itself, using the merge base and digest the
  `--json` pass prints, and drops the plain pass. This removes the dependency
  on the script's wording. We didn't choose it because it moves the decision
  of whether a person approved the additions from the trunk's script into
  wfctl, and `pre-open-runs-trunk-import-check.md` gives that decision to the
  trunk's copy.
- Counting only output printed after the `merge base` line. We didn't choose
  it because the notes read fails after that line, so it misreads the same
  failures the baseline does.

## Consequences

A git failure or crash while the script reads the notes is an error the user
sees, in the script's own words. Pre-open now depends on the start of one line
the trunk's script prints. If the trunk rewords it, every widening becomes an
error until pre-open follows, which still blocks the PR.

## Verification

1. The real script, run on an unapproved widening, gives an `import-approval`
   problem that needs a person.
2. The real script, with a notes read that fails after the `merge base` line,
   gives an error, not a person problem.
3. A plain pass that prints the unapproved line and a traceback on stderr gives
   an error.

## Log

- 2026-12-05  proposed  — #974: a failure after the `merge base` line read as
  unapproved, and the option the 810 record rejected fixes it without changing
  the trusted script
- 2026-12-06  accepted  — the maintainer approved it in the #974 session
