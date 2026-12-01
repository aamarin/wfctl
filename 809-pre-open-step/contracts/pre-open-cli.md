# Contract: `wfctl pre-open` and the surfaces that read its result

## `wfctl pre-open`

No arguments. Runs from any directory inside the branch's checkout.

Clean run, exit 0:

```
✓ pre-open: nothing found at e4f5a6b, recorded
```

Problems, printed grouped by kind, `fix` first:

```
✗ to fix
  809-pre-open-step touches docs/architecture/x.md, but its spec folder says no boundary moved.
  The record answers the boundary question, so delete the exception:
  rm /…/exceptions/boundary.md
⚠ needs a person
  pre-open-is-pipeline-step (proposed)
  auto-approve is on, so this goes in the PR body
2 problems at e4f5a6b, recorded
```

Each problem's `lines` print indented two spaces under its group, once. The
contradiction's lines are the guard's block without its leading `✗ `. With
auto-approve off, the `needs a person` group ends with `ask the user to
accept or reject each one` and `ask the user before opening the PR` instead of
the PR-body line.

A result from a tree with uncommitted changes exits 1, since the step reads it
as stale. With no problems it prints one line:

```
⚠ pre-open: nothing found at e4f5a6b, but the tree has uncommitted changes, so the step reads this result as stale; commit and run it again
```

With problems, the usual output ends with `⚠ the tree has uncommitted changes,
so the step reads this result as stale`.

A check that couldn't finish, exit 1, with the error written to the pre-open
result:

```
✗ the pre-open checks couldn't finish: git diff failed: bad revision
```

| Situation | Exit |
| --- | --- |
| no problems | 0 |
| only `person` problems, auto-approve on | 0 |
| any `fix` problem | 1 |
| any `person` problem, auto-approve off | 1 |
| a check couldn't finish | 1 |
| the tree had uncommitted changes | 1 |

## `wfctl status`

The `pre-open` row follows `data-model.md`'s state table. Examples:

```
pre-open     ▶  not run on e4f5a6b  ← current
pre-open     ▶  stale — checked at a1b2c3d, HEAD is e4f5a6b  ← current
pre-open     ▶  1 to fix: owns-a-thing  ← current
pre-open     ▶  waiting on you: pre-open-is-pipeline-step  ← current
pre-open     ●  1 for the PR body
pre-open     ●
```

`next_command` is `/pre-open` while the row is current.

## `wfctl check-body`

Two new finding lines, printed with the existing `⚠` prefix:

```
pre-open: not run on e4f5a6b — run `wfctl pre-open`
pre-open: stale — checked at a1b2c3d, HEAD is e4f5a6b — run `wfctl pre-open`
pre-open: the body doesn't mention pre-open-is-pipeline-step, which needs a person
```

The first form is `pre-open: <display> — run \`wfctl pre-open\``, printed
for any in-progress state with no reason, with the text taken from `assess()`.
A check that couldn't finish at HEAD prints `pre-open: <reason>` with no
command, since a re-run rarely clears it. An attended `person` problem prints
neither, since the step and the guard hold that run. The last form is printed once per `person`
problem whose subject the body doesn't contain. Outside a git repository
neither prints.

## Names the package exports

`wfctl.evidence` exports `Problem`, `CHECKS`, `run_checks`, `load_result`,
`write_result`, and `assess`. `cli.py` imports them from there.

## The guard

Unchanged refusal cases. When both record checks find something, one refusal
prints the contradiction block, then the unaccepted block. A single problem
prints exactly the text it prints today.
