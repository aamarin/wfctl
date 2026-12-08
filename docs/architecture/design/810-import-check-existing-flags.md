---
status: proposed
governs: evidence-and-derivation
---

# Pre-open reads the import check through the flags it already has

## Context

The pre-open step runs the trunk's copy of `.github/scripts/check_imports.py`
on the branch (`pre-open-runs-trunk-import-check.md`). For each mode it needs
to tell three outcomes apart:

1. The check found nothing.
2. The check found problems. The rule check's problems are for the agent to
   fix, and the approval check's problems need a person.
3. The check couldn't run, so pre-open records an error instead of a result.

The script exits with 0 or 1. In the rule check, 1 always means problems. In
the approval check, 1 means either an unapproved widening or a git failure,
such as a trunk ref that doesn't exist. If pre-open reads every 1 as a
widening, a git failure asks the user to approve additions that may not
exist.

## Verified

- `check_imports.py`, `main`: the rule check prints each failure and returns
  1, or prints a `✓` line and returns 0. It turns an unsafe path, a file that
  isn't UTF-8, and a syntax error into failures, so those exit 1 too.
- `check_imports.py`, `approval_check`: returns 1 for a missing base ref, a
  missing merge base, a git error, and unapproved additions. With `--json` it
  prints the merge base, the additions, and their digest, returns 0, and
  doesn't read the approval notes.
- `check_imports.py`, `TRUSTED`: lists the script itself, so a branch that
  changes the script adds a `changed .github/scripts/check_imports.py` line.
- `wfctl/_review_notes.py`, `run_approve_imports`: reads the trunk's copy with
  `git show <trunk>:.github/scripts/check_imports.py`, writes it to a
  temporary file, and runs it with `--approvals --base <trunk> --json`.
- `.github/workflows/review.yml`, lines 110 - 112: runs the trunk's copy in
  both modes.
- `wfctl/evidence/_pre_open.py`, module docstring: its top level loads only
  the standard library and `_record_gate`, since the worktree guard imports
  it before every shell command.
- On this tree, the rule check took 0.55s and the approval check 0.08s.

## Assumed

- An exit code other than 0 or 1 means the script couldn't run. `argparse`
  exits 2 on a flag the script doesn't know, which also counts as an error.
  This bet breaks if a later version of the script uses a third code for a
  finding.
- A widening that has an approval note on `origin` but not in the local clone
  reads as unapproved. Pre-open then asks a person about an approved widening,
  which costs the user a question and nothing more.

## Direct baseline

Run each mode once. Exit 0 means nothing found. Exit 1 means problems, and
the problem's lines are what the script printed. Any other exit is an error.
For the approval check, this reads a git failure as a widening that needs a
person.

## Decision

Pre-open runs the approval check in two passes. The first pass adds `--json`.
If it fails, the check couldn't run. If it lists no additions, the check
found nothing. Otherwise the second pass runs the check without `--json`,
where exit 0 means a person already approved the additions, and exit 1 means
nobody has. The rule check runs once, as in the baseline.

The two modes are two entries in the step's check list, `import-rules` and
`import-approval`, in a new module beside `_pre_open.py`. Each entry reads the
trunk's copy of the script, and finds nothing if the trunk has none.
`wfctl arch approve-imports` and the pre-open step share the script's path as
one constant.

## Diagram

```
          baseline                          decision

  ┌────────────────┐                ┌────────────────┐
  │ wfctl pre-open │                │ wfctl pre-open │
  └───────┬────────┘                └───┬────────┬───┘
          │ runs                        │ runs   │ runs, only when
          │ --approvals                 │ --json │ additions exist
          ▼                             ▼        ▼
  ┌────────────────┐                ┌────────────────┐
  │ trunk's copy   │                │ trunk's copy   │
  │ exit 1: git    │                │ unchanged      │
  │ failure OR     │                └────────────────┘
  │ widening       │
  └────────────────┘
════ trusted file: a change waits for approve-imports ═════════
```

Both graphs keep the script above the line, unchanged. The decision adds one
call, so it costs one more run of a check that takes 0.08s on this tree.
Neither graph moves the trusted-file line. The alternative below would move
it.

## Considered

- A new flag on the script, such as `--pre-open`, that prints each problem
  with its kind as JSON. We didn't choose this because the script is a
  trusted file. A change to it waits for the user to run `wfctl arch
  approve-imports`. Pre-open also runs the trunk's copy, which wouldn't have
  the flag until this change merged, so the step couldn't use it on this
  branch.
- Reading the approval check's printed text and matching `✗ This branch
  adds`. This works and needs one run. We didn't choose it because it ties
  pre-open to the script's wording, and the trunk's copy can reword the line
  in a change pre-open never sees.
- One entry in the check list that runs both modes. It works equally well. We
  chose two entries so that the result names each mode, and `wfctl status`
  says which mode didn't run when a result is stale.

## Consequences

A git failure in the approval check is an error the user sees, not an
approval request. The script's behavior stays exactly what CI runs, so
pre-open and the `review` job can only disagree when the local trunk ref is
behind `origin`.

## Verification

1. A branch whose change adds a forbidden import gets an `import-rules`
   problem to fix from `wfctl pre-open`.
2. A branch that adds a baseline line gets an `import-approval` problem that
   needs a person. With an approval note on HEAD, it gets none.
3. A trunk ref that doesn't exist gives an error, not an `import-approval`
   problem.
4. A repository with no script on its trunk records both checks as run, with
   nothing found.

## Log

- 2026-12-04  proposed  — #810: pre-open needs three outcomes from a script
  that exits with two codes, and changing the script waits on a person
- 2026-12-05  amended   — the plain pass's exit 1 now reads as unapproved only
  with the script's unapproved line and nothing on stderr, as
  `974-approval-reads-unapproved-line.md` decides; the two passes stand
