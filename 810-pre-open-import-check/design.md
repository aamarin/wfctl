# The pre-open step runs the import check on the final branch

Contexts: evidence-and-derivation

## Problem Statement

The pre-open step runs the import check on the branch that will open, after
the review groups commit their fixes. A review fix that adds a forbidden
import, or a widening nobody approved, shows up in `wfctl pre-open` before the
PR opens.

## Who this is for, and what success looks like

The agent running the pipeline is the first reader. It acts on a problem to
fix and leaves a problem that needs a person to the user, or to the PR body
under auto-approve. The user is the second reader. They see a widening before
CI's `review` job fails on the PR.

Success is the issue's Done when: a review fix that adds a forbidden import is
found in the pre-open step, before the PR opens. A widening the fix adds is
found there too.

Both answers come from #810 and #813. Auto-approve is on, so they weren't
asked.

## What exists today

The premise check found that half of the issue is already covered:

1. `wfctl verify` and `wfctl verify --light` both run the branch's copy of
   `check_imports.py` (`wfctl.json`, since 2026-11-02). The light pass runs
   after every review fix, and the full pass runs before pre-open. So a review
   fix that imports through a module already fails locally.
2. Nothing local runs `check_imports.py --approvals`. A review fix that adds a
   baseline line makes the rule check pass, and only CI's `review` job finds
   the widening, once the PR is open.

The change still runs both modes in pre-open. `pre-open-is-pipeline-step.md`
adds the import check to the step's list, and pre-open runs the trunk's copy,
which can disagree with the branch's copy that `verify` runs.

## Recommended Direction

The pre-open step gains two checks, `import-rules` and `import-approval`. Each
reads `.github/scripts/check_imports.py` from the trunk ref pre-open already
uses, writes it to a temporary file, and runs it with `python -I` on the
branch's tree, the way `wfctl arch approve-imports` does.

1. `import-rules` runs the script with no flags. Exit 1 is one problem to fix,
   whose lines are what the script printed.
2. `import-approval` runs `--approvals --base <trunk> --json` first. A failure
   is an error, and no additions is nothing found. With additions, it runs
   `--approvals --base <trunk>` without `--json`. Exit 0 means a person
   approved them, and exit 1 is one problem that needs a person, listing the
   additions.
3. If the trunk has no copy of the script, both checks find nothing. That
   covers every repository except this one.

The "needs a person" trailer in `wfctl pre-open` changes from "ask the user to
accept or reject each one" to "ask the user about each one", since an import
widening isn't accepted or rejected.

### Level 1: what `wfctl pre-open` prints

Each state below was read in that state and judged true.

The trunk has no copy of the script, or the branch adds nothing and imports
follow the map. Unchanged from today:

```
✓ pre-open: nothing found at 1a2b3c4, recorded
```

A review fix imports through a module:

```
✗ to fix
  import check: an import breaks the Context Map
  <what check_imports.py printed, indented>
1 problem at 1a2b3c4, recorded
```

A review fix adds a baseline line, auto-approve off:

```
⚠ needs a person
  approve-imports: this branch adds 1 line the import check reads, and nobody has approved it
    baseline  wfctl/_new.py evidence
  To keep it, the user runs `wfctl arch approve-imports` in their own terminal.
  To drop it, revert it and make the change another way.
  ask the user about each one
  ask the user before opening the PR
1 problem at 1a2b3c4, recorded
```

The same, auto-approve on. The step reads done, and `check-body` asks the PR
body to name `approve-imports`:

```
⚠ needs a person
  approve-imports: this branch adds 1 line the import check reads, and nobody has approved it
    baseline  wfctl/_new.py evidence
  To keep it, the user runs `wfctl arch approve-imports` in their own terminal.
  To drop it, revert it and make the change another way.
  auto-approve is on, so this goes in the PR body
1 problem at 1a2b3c4, recorded
```

A person already approved the additions: nothing printed for the check, so
the run prints the `✓` line above.

The branch edits `check_imports.py` itself: the trunk's copy lists
`changed .github/scripts/check_imports.py <blob>` as an addition, the same
state as the baseline line. This is true, since CI's `review` job reports the
same addition.

The trunk ref is missing, or the script exits with neither 0 nor 1:

```
✗ the pre-open checks couldn't finish: import-approval: <the script's output or git's error>
```

Every state above has a level-3 consequence:

1. The rule check's problem keeps the script's text, so pre-open passes the
   output through and doesn't parse it.
2. A git failure must not read as a widening, so the approval check runs
   `--json` first (`810-import-check-existing-flags.md`).
3. The trailer is shared by every person problem, so it can't name a
   record-only action.
4. The problem's subject is `approve-imports`, since `check-body` asks the
   body to name the subject, and the body names that command when it
   describes the widening.

## Boundaries and Ownership

The trunk's copy of the import check decides what pre-open reports about
imports. The branch's copy shouldn't decide, since the agent can edit it.
wfctl decides which checks pre-open runs, and the repository doesn't declare
them in `wfctl.json`. Both are in `pre-open-runs-trunk-import-check.md`,
accepted by the agent under auto-approve.

No context boundary moves. The new module sits in evidence-and-derivation
beside `_pre_open.py`, and `_review_notes.py`, which already names the script,
is in the same context.

This change isn't a security control change. The `review` job still fails
until the user runs `wfctl arch approve-imports`, and that command is
unchanged. Pre-open reports a widening earlier, and under auto-approve an
unattended run reaches an open PR with a failing `review` check, as it did
before.

## Level 3: checked and assumed

| checked | assumed |
|---|---|
| The rule check exits 1 for every failure, including unsafe paths and syntax errors (`check_imports.py`, `rule_check`) | An exit other than 0 or 1 means the script couldn't run |
| The approval check exits 1 for a git failure and for unapproved additions (`approval_check`) | A local clone missing an approval note that `origin` has reads as unapproved, and costs one question |
| `--json` returns 0 with the additions and doesn't read notes | `origin/main` is fresh enough. Pre-open doesn't fetch |
| `approve-imports` already runs the trunk's copy through `git show` and a temporary file (`_review_notes.py`) | |
| `_pre_open.py` loads only the standard library at its top level, for the guard | |
| The two modes take 0.55s and 0.08s on this tree | |
| All three modules are in evidence-and-derivation (`check_imports.baseline`) | |

## Software design decisions

- docs/architecture/design/810-import-check-existing-flags.md — pre-open reads the import check through `--json` and the plain approval run, without changing the script

## Key Assumptions to Validate

- [ ] The script's exit codes stay 0 and 1. A test pins the three outcomes
      against this repository's own script.
- [ ] The `import-approval` problem's subject appears in a PR body that
      describes the widening. #813 writes that body, so check its draft
      against `check-body`.

## MVP Scope

In:

1. The two checks and their module, with the script path shared with
   `approve-imports`.
2. The trailer change, and the `pre-open` skill text that says what to do
   with an import problem.
3. Tests for each state in Level 1.

Out: everything in Not Doing.

## Not Doing (and Why)

- The PR-side approval and listing the additions in the PR body. That's #813,
  which depends on this change.
- A `pre_open` key in `wfctl.json`. One script doesn't justify a contract
  with every repository.
- A change to `check_imports.py`. It's a trusted file, so a change waits on
  `approve-imports`, and pre-open's trunk copy wouldn't have it until merge.
- Fetching the trunk in pre-open. The step doesn't use the network today, and
  a stale trunk only makes pre-open less current than CI.
- Any change to `wfctl/_pipeline.py`. The step's list of checks lives in
  `_pre_open.py`, so the pipeline needs nothing, and #946 is editing that
  file.

## Variations considered

1. Branch's copy in pre-open, as `verify` runs it. Set aside because the
   agent can edit that copy.
2. Only the approval check, since `verify` covers the rules. Set aside
   because the trunk's rules can differ from the branch's, and the record
   adds the import check to the step's list.
3. A JSON mode added to the script. Set aside for the trusted-file reason in
   Not Doing.

## Open Questions

None that block the spec. #813 decides what the PR body says about the
widening.
