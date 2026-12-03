---
status: accepted
governs: design-method
---

# The test plan records a content hash for each input it read

## Context

A test plan is only as current as the inputs it was derived from. When the
spec gains a requirement, the testing policy is superseded, or the issue body
changes after the plan was written, the plan's obligations can be wrong without
anything showing it. #877 asks that a material change to applicable inputs be
detectable. It also leaves exact enforcement to design review and rules out a
universal schema, and `test-plan-in-spec-folder.md` keeps the plan out of
`wfctl status` for the same reason.

`a-rule-is-expressed-as-a-check.md` applies here. A stale plan is visible in
artifacts the work already produces, the plan and its inputs, so the rule
belongs in a check eventually. This record decides what the plan records so
that the comparison is mechanical now and a wfctl check can read the same table
later.

## Verified

- The worktree guard refuses `git hash-object <path>` and `sha256sum <path>`
  when the path is in the spec folder, since the spec root here is its own
  worktree (`/workspaces/wfctl-specs`). It allows
  `cat <path> | git hash-object --stdin`, which prints the same blob id.
- `git hash-object` on a committed, unmodified file prints the blob id that
  `git rev-parse HEAD:<path>` prints, so a record's identity matches what git
  shows for it.
- A sub-feature branch resolves to its parent's spec folder through
  `delivery.md` (`resolve_spec_dir` in `wfctl/core/_paths.py`), so its plan and
  the plan's inputs are the same files the parent hashed.
- `wfctl issue content <n>` prints the issue's title and body as plain text,
  which can be hashed the same way. On GitHub, it prints the same id whether
  `gh` runs with the `GITHUB_TOKEN` login or the one stored in its config.
- `wfctl issue view <n>` isn't stable enough to hash. It prints the issue's
  links, labels, project, and comment count beside its text. #877's own plan
  went stale this way on 2026-12-02 while its body had been unchanged since
  2026-11-27.

## Assumed

- A change to an input's bytes is a fair signal that the plan needs another
  look. A reformatted spec gives a false alarm, which costs one re-read. If
  false alarms turn out to be frequent, hashing only the sections the plan cites
  would be the fix.
- The issue's title and body change only when someone edits them. A new
  comment leaves the hash the same. We didn't include comments because the
  agent writes comments on its own issue, and each one would send it back to
  `/test-planning`. A decision made in a comment reaches the plan once it's
  written into the issue body or the spec.

## Direct baseline

The plan lists its inputs by path, with no identity. A later step that wants to
know whether the plan is current re-reads every input and decides whether
anything relevant changed. That's a judgment by whichever agent is running the
step, with nothing to compare against, so two runs can disagree and neither can
show its reasoning.

## Decision

The plan's `Inputs` section is a table with one row per input and two columns:
the input, and its identity. A file's identity is its git blob id, computed
with `cat <path> | git hash-object --stdin`. An issue's identity is the blob id
of what `wfctl issue content <n>` prints, which is the title and body alone.
A tracker that can't print them alone leaves the verb out. A step then can't
compute the issue's identity, so it stops and reports the failed lookup, as it
does for any other. An accepted record is listed by its path
like any other file.

Every step that refines or reads the plan recomputes each identity before using
it. Any mismatch sends the agent back to `test-planning` to refine the plan,
which updates the row once the plan reflects the change. The analyze step
reports a mismatch as a finding, and the implement step stops on one.

A planning file in the spec folder with no row counts as a mismatch too, such
as a `contracts/` file added after the plan was written. The planning files are
a fixed list in the plan's contract, so every step lists the same ones. The
issue and the records are checked only through the rows the plan already has.

## Diagram

```
          baseline                              decision

  test-plan.md ── lists ──► input paths     test-plan.md ── lists ──► input paths
                                                 │                     │
                                                 └ identity (new) ◄────┘ hashed
═════ the plan is not in wfctl status (test-plan-in-spec-folder) ═════════════════
  later step ── re-reads ──► inputs         later step ── recomputes ──► identity
       │                                          │
       └─ judges "changed?" (no record)           └─ compares to plan row (new)
```

Both graphs have the same three parts: the plan, its inputs, and a later step.
The decision adds one column and one comparison. The baseline asks the later
step for a judgment, and the decision asks it for an equality test anyone can
repeat. Adding a new kind of input touches one row in the decision, and every
reader's judgment in the baseline.

## Considered

- A wfctl check, such as a `wfctl test-plan check` command run by analyze and
  by `wfctl verify`. `a-rule-is-expressed-as-a-check.md` points this way. We
  didn't choose it for this branch because #877 leaves enforcement to design
  review, and a check fixes the plan's format before three demonstration cases
  have tried it. The table here is the format such a check would read, so the
  follow-up adds code and changes no plan.
- The commit hash of `HEAD` when the plan was written. We didn't choose it
  because every commit changes it, so the plan would read as stale after each
  unrelated commit, and it says nothing about spec files outside the
  repository.
- File modification times. We didn't choose them because restoring a spec
  folder from `specs-trunk` stamps every file with the same time, and
  `store-specs-implement-pass.md` already rejected timestamps for that reason.
- No identity, the direct baseline. We didn't choose it because it leaves
  "detectable" to the judgment of the agent the plan constrains.

## Consequences

A stale plan shows up as a hash mismatch at the next step that reads it, and
anyone reviewing the plan can repeat the comparison. The rows add a few lines
to every plan, including the short plan for a non-behavioral edit.

The comparison is still run by an agent following prose, so a run that skips it
leaves no trace. That gap closes when the follow-up check lands.

## Verification

- Edit the spec of a demonstration feature after its plan is written, run the
  analyze step, and confirm it reports the mismatch.
- Run the hash command on a spec-folder file from a feature worktree and
  confirm the worktree guard allows it.

## Log

- 2026-12-01  proposed  — #877 decides how a test plan shows that its inputs changed
- 2026-12-01  accepted  — the maintainer approved it in the #877 session
- 2026-12-01  amended   — a planning file with no row counts as a mismatch, from CodeRabbit's review of PR #924
- 2026-12-02  amended   — the issue's identity hashes its title and body through the new `content` verb, since `issue view` output changed with no edit; the maintainer approved it in the #877 session
