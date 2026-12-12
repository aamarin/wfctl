# Post-code testing review in the review panel

Contexts: design-method

This design was written under auto-approve. Each gate below was answered here
instead of to a person, and the maintainer reviews it at the PR.

## Problem Statement

Once a change's code exists, an independent reviewer checks its tests against
the test plan and reports, for every obligation, whether a test verifies it,
the policy exempts it, a person accepted the risk, or it's still unresolved.
The reviewer runs in the review panel the repository already uses, and a
passing suite, a finished plan, or a report from an earlier commit doesn't
count as adequate testing.

## Recommended Direction

The post-code testing review is a review group that a repository adds to
`wfctl.json`, with `testing-review` as its skill
(`post-code-testing-review-group.md`). It runs after `security` and `code`,
under the same runs, rounds, sign-offs, and commit freshness as every group.
wfctl's Python code doesn't change. The work is the post-code section of the
`testing-review` skill, its rubric, report contract and examples, one
paragraph in `fanning-out-code-review`, and the docs that show a repository how
to add the group.

The reviewer reads the test plan, the accepted testing policy, the commits in
the run, and the plan's `Implementation` section. It assesses the four
dimensions accepted in #623:

1. Requirements and risk coverage: every in-scope behavior has an obligation,
   and the reviewer challenges which ones the plan picked.
2. Plan fulfillment: every obligation is verified or has a disposition, and an
   exemption or accepted risk never reads as a passing test.
3. Structural coverage: the `Gaps` table accounts for each uncovered decision
   in the changed lines, judged against the policy and with no percentage
   threshold of its own.
4. Defect detection: each new test can fail for the defect it guards against,
   by its recorded failing commit and failure line, or by mutation or
   exploration evidence from #880 when there is some.

The report adds an obligation table and the plan's identity to the panel's
report (`879-testing-report-shape.md`). The panel coordinator applies the
testing review's reconciliation rules at Step 5
(`879-testing-findings-reconciliation.md`).

#878 creates the `testing-review` skill and its pre-code section. This branch
adds the post-code section after #878 merges, and reuses its shared parts:
inputs, the report's frame, evidence identity, and what the reviewer may not
do.

### Who this is for, and what success looks like

The idea-refine questions are answered from the issue, under auto-approve:

1. The maintainer is the reader. They see at the PR which obligations are
   verified and which ones wait on them, without opening the spec folder.
2. The agent running the panel follows the reconciliation rules, so it can't
   close a testing finding on its own authority.
3. Success is #879's acceptance. A missing critical case, a weak assertion,
   and an unjustified exclusion each produce a finding while the suite
   passes. A report from an earlier commit doesn't count, and an exemption
   stays distinct from a passing test. Security and code review and the merge
   checks work as before.

Three variations were set aside, each in one line:

1. A testing review folded into `code-review`: that skill is derived from an
   upstream, so the edit doesn't last (`post-code-testing-review-group.md`).
2. A built-in group in every repository: the pilot in #881 decides whether
   the cost pays off first.
3. wfctl binding the plan's identity into the run's freshness: #873 owns
   freshness rules, and most post-review plan edits already reach a person.
   A rewritten expected outcome doesn't until #873's check exists.

## Level 1: behavior

Each state below shows the text a reader sees, and whether it's true in that
state.

A repository with no testing group sees no change:

```text
$ wfctl review groups
security  reviewing-security  s1 s2 s3 claude
code      code-review         c1 c2 c3 claude
```

True. The repository didn't add the group, so nothing runs.

A repository that adds the group sees it last:

```text
$ wfctl review groups
security  reviewing-security  s1 s2 s3 claude
code      code-review         c1 c2 c3 claude
testing   testing-review      t1 t2 t3 claude
```

True. Custom groups run after `security` and `code`.

A testing report at the run's head, with every obligation accounted for:

```text
## Testing review: 879-post-code-testing-review

Reviewed: 9f8e7d6
Plan: 3f1c9e2a…
Policy: docs/architecture/testing-policy.md

| Obligation | Status | Evidence | Finding |
| --- | --- | --- | --- |
| O1 | verified | C1 tests/test_status.py::test_stale_plan_stops_implement, failed at a1b2c3d, passes at 9f8e7d6 | |
| O2 | unresolved | C2 asserts the exit code only | 1 |
| O3 | exempted | policy exemption for a README edit, claim in the commit message | |
| O4 | accepted risk | maintainer, issue comment on #42 | |
| O5 | withdrawn | merged into O1 | |

WARNING  tests/test_x.py:L40 — C2 checks the exit code and not the message O2 expects → assert the stale line

Verdict: Request changes (1 unresolved obligation)
```

True. `wfctl review check` counts it, since the `Reviewed` line names the head
and the verdict is last. The unresolved row shows why it asks for changes.

A report from an earlier commit:

```text
testing run 002 · head 9f8e7d6
t1 claude ✗ names a1b2c3d, not 9f8e7d6
incomplete: 1 of 3 expected reports missing
```

True. wfctl doesn't count a report for another commit, so the earlier result
can't stand in for the current one.

A fix commit after the testing run:

```text
✗ testing hasn't reviewed 1 commit: 4e5f6a7
```

True. The guard refuses `gh pr create` until the group reviews the fix, as it
does for every group.

A plan with no `test-plan.md`, or with its `Implementation` section still
pending:

```text
BLOCKER  test-plan.md — the spec folder has no test plan, so no obligation can be checked → run /test-planning, then implement against it
```

True. The reviewer can't assess an empty plan as adequate, and every
obligation it can't read is unresolved.

The coordinator's table for an unresolved obligation it can't fix:

```text
| 1 | t2 claude | O2's test checks the exit code only | escalated — O2 needs the maintainer; listed in the PR body |
```

True. The coordinator doesn't reject it without evidence, and the PR body
names it under auto-approve.

Each level-1 decision has a level-3 consequence:

| Level-1 decision | Level-3 consequence |
| --- | --- |
| No change for a repository without the group | No Python change, and no default group |
| The report shows every obligation | Obligation table in the report contract |
| An older report doesn't count | The report keeps the `Reviewed` line and verdict rules |
| An unresolved finding goes to a person | The reconciliation rules and the pointer in the panel skill |

## Boundaries and Ownership

Recorded in `post-code-testing-review-group.md`, accepted by the agent under
auto-approve.

1. The testing reviewer decides whether each obligation is met at the reviewed
   head and whether its evidence is adequate. The implementing agent
   shouldn't, since it would be grading its own tests.
2. wfctl checks whether the testing group reviewed the current head, as it
   does for every group.
3. The maintainer decides whether a risk is acceptable and whether an
   exception is allowed.
4. The implementing agent records evidence in the plan's `Implementation`
   section (`implementation-evidence-in-test-plan.md`), and never writes
   accepted risk.

The reviewer shares the worktree with the other reviewers. It reads, runs
read-only commands, and writes only its report. A replay that needs a
different commit checked out, such as rerunning a test at the parent of its
fix, belongs to the isolated execution from #880. Until #880 ships, the
reviewer judges a failing-commit claim from the recorded failure line and the
commit's diff, and marks the case "not replayed".

## Level 3: design

| Checked | Assumed |
| --- | --- |
| `_review_config.py:314` lets any group name its own skill, and checks only that it's a skill name | #878 names the shared inputs in a table, which the `Plan` and `Policy` lines join |
| Custom groups run after `security` and `code` (`fanning-out-code-review` Step 1) | Every plan disposition maps to one of the four statuses |
| `_review.py:1266-1288` counts a report by its `Reviewed` line and last-line verdict | The `testing-review` file layout from #878 has room for a post-code section and references |
| `fanning-out-code-review` is wfctl's own, and `code-review` and `receiving-code-review` are derived | A Claude reviewer can run `git hash-object` and `wfctl feature-paths` in the panel |
| The plan contract defines the dispositions, the case evidence, and the identity command | |
| `testing-review` isn't on `origin/main` as of 2026-12-06 | |

## Software design decisions

- docs/architecture/design/879-testing-report-shape.md — the testing report adds a plan identity and one row per obligation to the panel report
- docs/architecture/design/879-testing-findings-reconciliation.md — the panel skill points the coordinator at the testing review's reconciliation rules

## Decisions ledger

| # | Level | Decision |
| --- | --- | --- |
| 1 | behavior | a repository without the group sees no change |
| 2 | behavior | the report shows every obligation with one of four statuses |
| 3 | architecture | the testing review is a repository-added group, with no wfctl state |
| 4 | architecture | only a person accepts risk, and the coordinator rejects only with evidence |
| 5 | design | obligation table and plan identity in the panel report |
| 6 | design | the panel skill points at the testing review's reconciliation rules |
| 7 | design | replays that need a checkout wait for #880, and are marked "not replayed" |

## Key Assumptions to Validate

- [ ] #878's shared section fits the `Plan` and `Policy` lines. Check its
      merged skill before writing the post-code section.
- [ ] The example report counts under `wfctl review check`. A test feeds it to
      the counting function.
- [ ] A Claude reviewer finds the three seeded defects with the suite green. A
      walkthrough runs the reviewer on a seeded change in a scratch repository.
- [ ] The coordinator follows the pointer at Step 5. The same walkthrough
      checks the disposition table.

## MVP Scope

In scope:

1. The post-code section of `testing-review`: inputs, the four dimensions,
   the statuses, the report, what the reviewer may not do, and the
   reconciliation rules for the coordinator.
2. References with the rubric, the report contract, and examples for a
   missing case, a weak assertion, and an unjustified exclusion.
3. The paragraph in `fanning-out-code-review` Step 5.
4. `docs/reference.md`, and any other page that lists review groups, showing
   how to add a testing group.
5. Tests: the example report counts, the panel skill's pointer names an
   existing heading, and the skill ships and cross-references.
6. A walkthrough in a scratch repository for #879's acceptance.
7. The release note `changes/879.addition.md`.

Out of scope: wfctl's own `wfctl.json`, which gains the group when #881's
pilot decides, and any Python change.

## Not Doing (and Why)

- A default testing group: the pilot in #881 measures whether the cost pays
  off, and until then a repository opts in.
- Plan-identity freshness enforced by wfctl: #873 keeps today's freshness
  rules until it approves a replacement. The report names the plan's
  identity, so the check can be added later.
- Mutation or exploration runs: #880 designs the isolated execution, and this
  review reads its evidence when there is some.
- A new attempt counter: `review.rounds` already caps the group, and #867
  looks at consolidating the counts.
- Moving test code quality out of `code-review`: #879 keeps it there, and the
  testing review looks at what the tests prove against the plan.

## Open Questions

- Which reviewers and how many the pilot gives the testing group. #881
  decides this, and it doesn't block this branch.
- Whether a plan edit after the testing run should leave the group behind.
  #873 decides this.
