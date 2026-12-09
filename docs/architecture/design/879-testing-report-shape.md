---
status: proposed
governs: design-method
---

# The testing report adds an obligation table to the panel report

## Context

A testing reviewer in the review panel writes one report per run, and two
readers depend on it. wfctl counts the report toward the run, and the agent
running the panel reconciles its findings with the other reviewers'
(`post-code-testing-review-group.md`). The maintainer reads the outcome at the
PR.

#879 asks the report to keep four results apart: an obligation that a test
verifies, one the policy exempts, one a person accepted as a risk, and one
still unresolved. It also asks the report to name what it reviewed, so a
result from an earlier revision can't pass for a current one. The `code-review`
report lists findings against lines of the diff, so it has no place for an
obligation that has no line in the diff.

This record decides the report's shape. The section of the `testing-review`
skill that #878 creates holds the parts both modes share, such as inputs and
evidence identity, and this shape reuses them once that section exists.

## Verified

- `wfctl/_review.py:52` reads the reviewed commit from a line matching
  `Reviewed:` followed by hex digits, and `_review.py:1266-1288` counts a
  report only when that commit is the run's head and the last line, or the
  line before it, carries `Verdict` with `Approve` or `Request changes`.
- `code-review/SKILL.md` Step 5 writes each finding as `SEVERITY file:Lline —
  defect → fix`, ends with a pass trail and a verdict, and uses `BLOCKER`,
  `WARNING`, and `NIT`.
- `fanning-out-code-review/SKILL.md` Step 5 builds the disposition table from
  each report's findings, and gives a reviewer with no findings a row holding
  its coverage.
- `test-planning/references/plan-contract.md` gives each obligation an `O<n>`
  id that is never reused, a disposition from `planned`, `reused`,
  `exemption claimed`, `escalated`, `accepted risk (<person>, <where>)`, and
  `withdrawn (<reason>)`, and gives each case in the `Implementation` section
  a commit it failed at and a commit it passes at.
- `test-planning/references/plan-contract.md` computes a file's identity as
  `cat <path> | git hash-object --stdin`, the same way `/plan-review` does.

## Assumed

- #878's shared section names the inputs of a review and their identities in
  a table like the plan's `Inputs`. If #878 settles on another form, the
  `Plan` and `Policy` lines below move into it, and the obligation table is
  unchanged.
- A reviewer can map every plan disposition to one of the four statuses
  without a fifth. A disposition the plan contract adds later breaks this, and
  the mapping table in the skill is the place to extend.

## Direct baseline

The testing reviewer writes the `code-review` report unchanged: findings in
the `SEVERITY file:Lline` form, then a verdict. An obligation with no test
becomes a finding against `test-plan.md`, and a met obligation doesn't appear.

## Decision

The testing report keeps everything wfctl and the panel read from a
`code-review` report, and adds three parts:

1. Under the `Reviewed` line, a `Plan` line with the identity of
   `test-plan.md` the reviewer read, a `Policy` line naming the accepted
   testing policy records it applied, and a `Verification` line saying
   whether a full pass, a light pass, or no verification is recorded at the
   head.
2. An obligation table with one row for every obligation in the plan. Each row
   holds the obligation's id, one of the four statuses, the evidence the
   status rests on (the test, and the commits it failed at and passes at),
   and the finding number when a finding concerns it. A withdrawn obligation
   gets a row marked `withdrawn` with its reason, so the row count matches the
   plan. The marker isn't a fifth status, and a withdrawal whose reason
   doesn't hold reads unresolved.
3. One section for each of the four dimensions from #623: requirements and
   risk coverage, plan fulfillment, structural coverage, and defect detection.
   Each section states what it checked, including when it found nothing.

The findings keep the `code-review` severities and form, with `test-plan.md`
or the test file as the location. The verdict stays last. It's `Request
changes` while any obligation is unresolved, or while a `BLOCKER` or
`WARNING` stands.

## Diagram

```mermaid
flowchart TB
  subgraph baseline
    direction TB
    B_wfctl["wfctl review check"] -->|reads Reviewed and Verdict| B_report["code-review report"]
    B_panel["panel coordinator"] -->|reads findings| B_report
    B_report -->|"finding per missing case"| B_plan["test-plan.md"]
  end
  subgraph decision
    direction TB
    D_wfctl["wfctl review check"] -->|reads Reviewed and Verdict| D_report["testing report"]
    D_panel["panel coordinator"] -->|reads findings and statuses| D_report
    D_report -->|"row per obligation (new)"| D_plan["test-plan.md"]
    D_report -->|"Plan identity (new)"| D_plan
  end
```

Both graphs have the same three readers and no new boundary. The decision adds
two arrows from the report to the plan: one row per obligation, and the plan's
identity. The change it absorbs is a new obligation added to the plan. In the
baseline, a met obligation leaves no trace, so a reader can't tell a checked
obligation from a skipped one. In the decision, the new obligation is one more
row, and a missing row is visible by counting.

## Considered

- The `code-review` report unchanged, the direct baseline. We didn't choose it
  because a met obligation leaves no line, so a review that skipped an
  obligation reads the same as one that checked it. It also has no place for
  the plan's identity.
- A separate machine-readable file, such as `t1.json`, beside the report.
  It would let a later check compare statuses and identities without reading
  prose. We didn't choose it because no check reads it yet, and wfctl counts
  only the markdown report. A second file is a second thing a reviewer can
  leave out. The `Plan` line keeps the later check possible
  (`post-code-testing-review-group.md`, Considered).
- Statuses that copy the plan's dispositions, such as `planned` and
  `reused`. We didn't choose it because a disposition records what the
  planning agent intended, and a status records what the reviewer found. An
  obligation can be `planned` and still unresolved when its test asserts too
  little.

## Consequences

A reader can check a report's completeness by counting its rows against the
plan's obligations. The coordinator reconciles statuses as well as findings,
so two reviewers who give one obligation different statuses disagree on the
record, and the disagreement becomes a finding.

The report gets longer. A plan with 30 obligations has 30 rows, even when
every one is verified.

## Verification

- A test feeds an example report from the skill to the function `wfctl review
  check` uses, and checks that it counts. This keeps the added parts from
  breaking the `Reviewed` and verdict rules.
- A walkthrough runs the testing reviewer on a change whose suite passes and
  whose plan has a missing case, a weak assertion, and an unjustified
  exclusion, and checks that each one appears as an unresolved row with a
  finding.

## Log

- 2026-12-06  proposed  — #879 decides the post-code testing report's shape
- 2026-12-06  revised   — the plan review found `withdrawn` read as a fifth status and no line for the verification result
