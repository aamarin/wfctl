---
status: accepted
diagram: data-flow
governs: design-method
---

# The post-code testing review runs as a review group

## Decision

A repository turns on the post-code testing review by adding a review group to
`review.groups` in `wfctl.json`, with `testing-review` as its skill. wfctl adds
no default group, no pipeline step, and no state of its own for it. The group
uses the runs, rounds, sign-offs, and commit freshness every review group
already has. As a result, a testing report counts only when it names the run's
head, and a commit after the run leaves the group behind like every other
group.

The testing reviewer gives every obligation in the test plan one of four
statuses: verified, exempted, accepted risk, or unresolved. It never edits the
plan or the tree. The agent running the panel can reject a testing finding only
by showing that the obligation is verified or exempted. Otherwise, it resolves
the finding with a fix commit, which the next run reviews, or by escalating it
to a person. Only a person accepts a risk.

## Boundary

```mermaid
flowchart LR
  subgraph impl ["implementing agent"]
    evidence["writes the plan's Implementation section"]
    fix["commits a fix, or escalates in the plan"]
  end
  subgraph wfctl ["wfctl"]
    run["review start: run.json with the head and commits"]
    count["review check: counts reports that name the head"]
  end
  subgraph reviewer ["testing reviewer"]
    read["reads the plan, the policy, the commits, and the evidence"]
    report["report: plan identity, a status per obligation, findings, verdict"]
  end
  subgraph person ["maintainer"]
    risk["accepts a risk or an exception"]
  end
  evidence -.->|"test-plan.md"| read
  run -.->|"run.json"| read
  read --> report
  report -.->|"report file"| count
  report -.->|"findings"| fix
  fix -->|"a new commit leaves the group behind"| run
  fix -.->|"escalation"| risk
  impl -. "accepted risk, or a rejection with no evidence" .-x report
  reviewer -. "edits the plan or the tree" .-x evidence
```

A solid arrow is a call the sender waits on, and a dotted arrow is a file read
later. The two refused edges are the decision. The implementing agent also runs
the panel, and it can't close a testing finding by accepting the risk itself or
by rejecting the finding without evidence. The reviewer can't change the files
it judges.

## Context

The testing methodology accepted in #623 asks for an independent assessment of
the tests once the code exists. The assessment checks whether each obligation
in the test plan is met, whether the assertions would catch a regression,
whether the uncovered decisions were handled, and whether each test can fail
for the defect it guards against. #879 delivers that assessment and asks for it
to reuse the review groups and reconciliation from #621 and #622, rather than
add a review process of its own.

Three pieces already exist:

1. The implementing agent records its evidence in the plan's `Implementation`
   section (`implementation-evidence-in-test-plan.md`).
2. The review panel runs every group a repository declares, each with its own
   skill and reviewers. wfctl decides which commits a run covers and whether
   each report counts (`review-covers-unreviewed-commits.md`).
3. The code review group validates an exemption claim, and the maintainer
   confirms it at the PR (`testing-policy.md`).

This decision connects the three, so an independent reviewer accounts for
every obligation before the PR opens.

## Direct baseline

The code review group reads the test plan, as it does until #879 ships, and
nothing is added. The `code-review` rubric reads the tests in the diff, and
its reviewers can open `test-plan.md` when the brief mentions it.

The rubric judges the diff, not the plan, so no reviewer has to account for
each obligation. An obligation with no test leaves no line in the diff to
comment on. This means a review that skipped an obligation looks the same as
one that checked it.

## Owns truth

The testing reviewer decides whether each obligation is met at the reviewed
head and whether its evidence is adequate. The implementing agent shouldn't
decide this, since it would be grading its own tests. wfctl can't, because
adequacy is a judgment about what a test proves, and wfctl's code doesn't parse
the plan.

wfctl checks whether the testing group has reviewed the current head, as it
does for every group. The reviewer shouldn't decide this, since a report
claiming it's current is the claim being checked. The agent shouldn't either,
since it would be grading its own panel.

The maintainer decides whether a risk is acceptable and whether an exception
is allowed, as the testing policy already states. An agent shouldn't, because
#623 allows no waiver invented in an unattended run.

## Considered

- The code review group reads the test plan, as in the direct baseline. We
  didn't choose it because no reviewer has to account for each obligation, so
  a missing case leaves no trace. Adding the testing rubric to `code-review`
  would fix that. However, `code-review` is derived from an upstream skill, and
  the next upstream pull reverts an edit there (`vendor-upstream-skills.md`).
- A built-in `testing` group in every repository, as `security` and `code`
  are. We didn't choose it because every repository that upgrades wfctl would
  then need a testing review on every change, and each group adds a round of
  reviewers to every commit. The pilot in #881 measures whether that cost pays
  off, so a repository opts in until then.
- A new pipeline step, or a sub-step under `review`, for the testing review.
  We didn't choose it because it would need its own record of what was
  reviewed, its own freshness, and its own rounds, which the review groups
  already provide. #879 rules out a second review process.
- wfctl records the test plan's identity in `run.json` and treats the group as
  behind when the plan changes after a run. The plan is in the spec folder,
  outside the branch's commits, so editing only the plan leaves the group
  current. We didn't choose it here for two reasons:
  1. #873 is researching what makes earlier evidence stale, and it keeps
     today's freshness rules until a replacement is approved.
  2. Most plan edits made after a review already reach a person. The
     maintainer confirms an exemption claim and a withdrawal at the PR, an
     escalation waits on a person, and only a person writes an accepted risk.
     The `/test-planning` run that escalates a testing finding may change
     nothing else. A refinement that rewrites an expected outcome after the
     review reaches no person, and that gap stays open until #873's check
     exists.

  The report names the plan's identity, so the check can be added later
  without changing the report.
- The reviewer writes its result into the plan's `Assessment` section, as
  `/plan-review` does before the code. We didn't choose it because a panel
  reviewer never edits a file the project reads back as evidence, and three
  reviewers writing one section would overwrite each other.

## Consequences

To turn the testing review on, you add a group to `wfctl.json`, such as
`{ "group": "testing", "skill": "testing-review", "reviewers": [ … ] }`. It
runs after `security` and `code`, so it also reviews their fixes, and its
reviewer ids start with `t`. wfctl's own `wfctl.json` gets the group once the
pilot in #881 decides it should.

`review.rounds` caps the testing group's runs the same way it caps every other
group. #867 asks whether wfctl counts review attempts in more than one place,
and this decision adds no new count.

If a finding leaves an obligation unresolved and the panel can't fix it, the
finding goes to a person. Under auto-approve, it goes in the PR body.

## Log

- 2026-12-06  proposed    — #879 decides where the post-code testing review runs and who decides each result
- 2026-12-06  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-06  amended     — #879 plan review: a refinement that rewrites an
  expected outcome after the review reaches no person, and that gap stays
  open until #873's check exists
- 2026-12-09  accepted    — approved at the permission prompt
