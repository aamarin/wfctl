# Pre-open checks step

Contexts: evidence-and-derivation, design-method

Mode: auto-approve was on for this brainstorm. Each gate's answer and its basis
are written here and in the records below, and the user approves them at the
PR.

## Problem Statement

After the last review group finishes and before a PR opens, one pipeline step
runs every check that needs the final branch. It lists every result together.
Under auto-approve, it records a result that needs a person for the PR body
instead of stopping the run.

## Recommended Direction

`pre-open` is a built-in pipeline step after `review`. Its command, `wfctl
pre-open`, runs each pre-open check against HEAD, prints every result, and
writes a pre-open result to the branch's state dir. The result records HEAD,
whether the tree was clean, and each result with its kind. The step reads that
result, never the agent's report, which is how `wfctl verify` and `implement`
already work.

Each result is one of two kinds. A result to fix is one the agent settles
itself, such as deleting a "no boundary moved" exception that a record now
contradicts. A result that needs a person is one only the user settles, such
as a record nobody has accepted. Attended, a result that needs a person stops
the step. Under auto-approve, the step is done and the PR body lists the
result. wfctl reads the approval mode each time it reads the step, so turning
auto-approve off makes the step stop again.

The step ships with the two record checks the guard already runs at `gh pr
create`. The guard keeps running them, since taking them out would loosen it.
#810 and #811 each add one check to the step's list.

### Phase 1 answers, under auto-approve

Basis: the issue, its epic #815, #816, and the handoff.

1. Who it's for: an unattended run that has finished its reviews, and the user
   who reads the PR it opens. Basis: #809's Done when.
2. What success looks like: the run reaches the step after its last review
   round, the step runs its checks on the final branch, and the PR body lists
   what they found. Basis: #809's Done when.
3. Constraints: the guard is a security control and stays as strict as it is;
   #810, #811, #812, and #905 stay out of this branch. Basis: the handoff.
4. Why now: #813 and #811 each need a place to run on the final branch, and
   both depend on this step. Basis: #813's Depends on, #815.

### Variations considered

1. Its own pipeline step with a recorded result. Chosen.
2. A section in `opening-a-change`. Set aside because nothing in `wfctl status`
   names it, and an unattended run skips a skill nothing triggers.
3. Fold the checks into `wfctl verify`. Set aside because verify runs the
   repository's own commands and is part of `implement`, which runs before
   review, so it sees the branch before the review fixes.
4. Have the guard run the whole check list at `gh pr create`. Set aside
   because every later check, including the import script in #810, would run
   inside a hook that runs before every shell command, and the guard still
   stops at the PR body rather than before it.
5. Read the checks live in `wfctl status`, with no recorded result. Set aside
   because #811's check is an agent's answer that wfctl can't recompute, and
   #810's script would run on every `status` call.
6. Move the record checks out of the guard. Set aside because it loosens a
   security control and needs its own threat model; #812 decides the
   auto-approve case.

## Behavior

### `wfctl status`, the `pre-open` row

Each state below is read in the state it describes.

Review not done yet. True, since the step covers reviewed work:

```
review       ▶  security, code: 1 commit unreviewed since 3f2a1c9  ← current
pre-open     ○
```

Review done, `wfctl pre-open` never run:

```
pre-open     ▶  not run on e4f5a6b  ← current
next: /pre-open
```

Run on an older commit, or on a tree that has changed since:

```
pre-open     ▶  stale — checked at a1b2c3d, HEAD is e4f5a6b  ← current
pre-open     ▶  stale — checked at e4f5a6b, tree has uncommitted changes  ← current
```

Run at HEAD, a result to fix:

```
pre-open     ▶  1 to fix: records contradict "no boundary moved"  ← current
```

Run at HEAD, a result that needs a person, attended. This carries a reason, so
an attended run stops here:

```
pre-open     ▶  waiting on you: pre-open-is-pipeline-step is proposed  ← current
```

Run at HEAD, a result that needs a person, auto-approve on:

```
pre-open     ●  1 for the PR body
```

Run at HEAD, nothing found:

```
pre-open     ●
```

A check couldn't reach an answer, such as a `git` call that timed out. No
pre-open result is written, so the row reads "not run" and the command's own
output names the error. True, since nothing was recorded.

### `wfctl pre-open` output

Every result is printed, grouped by kind, before the command exits:

```
$ wfctl pre-open
✗ to fix
  809-pre-open-step touches docs/architecture/x.md, which governs design-method,
  but its spec folder says design-method needs no new boundary.
    rm /…/exceptions/design-method/boundary.md
⚠ needs a person
  pre-open-is-pipeline-step (proposed): ask the user to accept or reject it
  auto-approve is on, so this goes in the PR body
2 results at e4f5a6b, recorded
```

Exit 1 when any result is to fix, or when a result needs a person and
auto-approve is off. Exit 0 otherwise, including under auto-approve with
results for the PR body. A clean run prints `✓ pre-open: nothing found at
e4f5a6b, recorded`.

### `wfctl check-body`

A fourth finding, beside verification, sections, and design exceptions:

```
pre-open: not run at HEAD — run `wfctl pre-open`
pre-open: the body doesn't mention pre-open-is-pipeline-step, which needs a person
```

### Level-1 decisions and their level-3 consequences

1. The step lists every result, not the first. Consequence: the record checks
   return a list, and the guard joins the same list
   (`809-check-returns-every-result.md`).
2. A commit or an edit after the run makes the step stale. Consequence: the
   pre-open result records HEAD and whether the tree was clean, read the way
   `verify.json` is read.
3. Under auto-approve, a result that needs a person doesn't stop the step.
   Consequence: the result carries a kind, and the step reads the approval
   mode at read time rather than storing the answer.
4. The PR body lists those results. Consequence: `check-body` reads the
   pre-open result and matches each result's subject, such as a record slug,
   in the body.

## Boundaries and Ownership

1. wfctl decides whether the pre-open checks ran against this HEAD and what
   they found. The agent shouldn't, since it would be grading its own work.
   See `pre-open-is-pipeline-step.md`.
2. wfctl decides whether a result that needs a person stops the step, from the
   approval mode at read time. The pre-open result doesn't store that answer,
   so a mode change takes effect with no re-run.
3. The guard keeps refusing on the record checks. The step doesn't replace it.

## Software design decisions

- docs/architecture/design/809-check-returns-every-result.md — each pre-open check is a function returning every result, and the guard and the step call the same record checks

The design-method context makes no structural choice: its changes add a
`/pre-open` command in the `/store-specs` shape and a step in
`opening-a-change`. That is claimed with `wfctl step none` for design-method.

## Level 3: checked and assumed

| Checked | Assumed |
| --- | --- |
| `_record_gate.refusal` returns the contradiction before reading any record's status | #810 and #811 fit a function of the branch, HEAD, and trunk |
| `_review_gate._judge` calls the record checks only when no group has pending commits | No check depends on another's result |
| The import baseline places `_record_gate`, `_review_gate`, and `_verify` in evidence | A record slug is a stable enough subject for `check-body` to match in the body |
| `verify.json` sits in the state dir from `resolve_agent_dir` | `/pre-open` fits the `/store-specs` wrapper shape |
| `review` is the last row in `_STEPS`, and insertion order is pipeline order | |

## Key Assumptions to Validate

- [ ] A record slug in the PR body is enough to show the user saw the result.
  Test: run `check-body` on a body that names the slug in prose.
- [ ] The guard printing every record problem, instead of the first, doesn't
  break a test that pins the old single-line refusal. Test: the suite.
- [ ] Exercise on a real branch after a review run, with at least one result of
  each kind, per the handoff.

## MVP Scope

In:

1. The `pre-open` step row, its evidence reader, and the `/pre-open` command.
2. `wfctl pre-open`, the pre-open result, and the stale reading.
3. The two record checks as functions returning every result, called by the
   step and the guard.
4. `check-body`'s pre-open finding, and the `opening-a-change` step that copies
   results into the PR body.

Out: every check after the first two.

## Not Doing (and Why)

- The import check — #810.
- The second boundary question on the final branch — #811.
- Moving the proposed-record refusal to the PR under auto-approve — #812. Until
  it merges, an unattended run lists the record for the PR body and then stops
  at the guard.
- Import approval on the PR — #813.
- Signing off after the last review round — #905.
- Repository-declared pre-open checks in `wfctl.json` — a contract with every
  consumer repository, and #810 decides whether it's needed.

## Open Questions

None blocking. Whether `wfctl pre-open` also reports unreviewed commits, or
leaves that to the step order, is left to the plan, since the step reads
pending until review is done either way.
