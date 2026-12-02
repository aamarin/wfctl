---
status: approved
governs: evidence-and-derivation
---

# Each pre-open check is a function returning every result

## Context

The pre-open step runs several checks, and each check can find more than one
problem. Two of the checks are the record checks the worktree guard already
runs at `gh pr create`, and #810 and #811 each add one more. The step has to
list every result, and the guard has to keep refusing on the same record
checks (`pre-open-is-pipeline-step.md`).

Currently, the record checks return one string. The `refusal` function in
`_record_gate.py` returns as soon as it finds a contradiction. If the branch
also changes a proposed record, the agent learns about that second problem only
after fixing the first.

## Verified

- `wfctl/_record_gate.py`, `refusal`: after `_context_contradiction` returns a
  message, the function returns it before reading any record's status.
- `wfctl/_review_gate.py`, `_judge`: calls `_record_gate.refusal(session,
  branch, head, coverage.trunk_ref)` only when no review group has pending
  commits.
- `.github/scripts/check_imports.baseline` places `_record_gate.py`,
  `_review_gate.py`, and `_verify.py` in the evidence context, so the step can
  call all three without crossing a context.
- `wfctl/_verify.py`, `record_path`: `verify.json` sits in the directory
  `resolve_agent_dir` returns, which is the branch's state dir.

## Assumed

- The import check in #810 and the boundary question in #811 can each be
  written as a function of the branch, its HEAD, and the trunk. If #811 needs
  the agent's answer as input, it reads that answer from the spec folder, the
  way `_design_exceptions` reads a design exception. If it needs more, the
  function's parameters grow.
- No check depends on another check's result, so the order they run in
  doesn't matter.

## Direct baseline

`wfctl pre-open` calls `_record_gate.refusal` and prints the string it
returns. Any string means the step isn't done. There is no kind, so the step
can't tell a result the agent fixes from one that needs a person, and it still
stops at the first contradiction.

## Decision

Each pre-open check is a plain function. It takes the session, the branch,
HEAD, and the trunk, and returns a list of results. A result is a named tuple
holding the check's name, its kind (to fix, or needs a person), and the lines
to print.

The step keeps its checks in one tuple in one module and runs every one.
Adding a check means writing one function and adding it to the tuple.

`_record_gate` splits its two rules into two such functions, one for the
contradiction and one for records nobody has accepted. Its `refusal` function
joins their results for the guard. That way the guard and the step call the
same two functions and can't disagree.

## Diagram

```
          baseline                          decision

  ┌──────────────┐  ┌───────────┐   ┌──────────────┐  ┌───────────┐
  │ wfctl        │  │ guard:    │   │ wfctl        │  │ guard:    │
  │ pre-open     │  │ gh pr     │   │ pre-open     │  │ gh pr     │
  └──────┬───────┘  │ create    │   └──────┬───────┘  │ create    │
         │ calls    └─────┬─────┘          │ runs     └─────┬─────┘
         ▼                │ calls          ▼ the tuple      │ calls
  ┌───────────────────────▼──┐     ┌─────────────────┐      │
  │ _record_gate.refusal     │     │ checks (new)    │      │
  │ one string, first        │     └──┬──────────┬───┘      │
  │ problem only             │        │          │          │
  └──────────────────────────┘        ▼          ▼          ▼
                                ┌────────────┐ ┌──────────────────┐
                                │ #810, #811 │ │ record checks:   │
                                │ (later)    │ │ contradiction,   │
                                └────────────┘ │ unaccepted (new) │
                                               └──────────────────┘
```

The two graphs differ by one tuple and one split. In the baseline, adding #810's
check means editing `refusal` or adding a second call in `wfctl pre-open`, and
either way the guard starts running it too. In the decision, adding a check
adds one arrow, from the tuple to the new function, and the guard's arrow stays
the same.

## Considered

- **A `Check` base class with a name, a kind, and a `run` method.** This is the
  Strategy pattern. We didn't choose it because each check varies in one
  behavior, the call, and a function carries that with no class to subclass.
  The name sits on the result instead.
- **Checks declared as commands in `wfctl.json`, the way `wfctl verify` reads
  its commands.** This lets a repository add its own check, and #810's import
  check is this repository's own script. We didn't choose it here because a
  `wfctl.json` key is a contract with every repository that uses wfctl, which
  is a level-2 choice. #810 decides whether a repository can declare its own
  check.

## Consequences

The guard now prints every record problem it finds, not only the first. A
branch with a contradicting record and a proposed record sees both lines in one
refusal.

If a check can't reach an answer, such as a `git` call that times out, `wfctl
pre-open` reports the error and writes a pre-open result that carries the error
and no problems. The step then stays in progress and names the error, the same
way the review step does. An earlier pre-open result at the same HEAD can't
leave the step done, since the new one replaces it.

## Verification

1. A branch with a contradicting record and a proposed record gets both results
   from one `wfctl pre-open` run, each with its kind.
2. For the same branch, the guard's refusal and the step's results name the
   same records.
3. A test adds a stub check to the tuple and sees its result printed and
   recorded, with no change to the guard.

## Log

- 2026-11-30  proposed  — #809: the step lists every result, and the record
  checks return only the first
- 2026-11-30  approved  — Andre, in the #809 session: "run them", asked of the
  three approvals blocking the PR
