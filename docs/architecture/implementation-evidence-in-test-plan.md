---
status: superseded
diagram: data-flow
governs: design-method
---

# The implementer records its test evidence in the test plan

## Decision

The implementing agent records what it built against the test plan in a new
section of `test-plan.md`, called `Implementation`. The section links each case
to the test that shows it, names the commit where each new test failed before
its fix and the line it failed with, and lists every uncovered decision in the
changed code with how it was handled. Only the implementing agent writes the
section, on both routes, and the post-code testing reviewer and the maintainer
judge it.

The agent never writes `accepted risk` and never calls its own tests adequate.
An uncovered decision whose expected outcome no source states goes to the
plan's `Escalations`, the same as a gap found while planning.

## Boundary

```mermaid
flowchart LR
  subgraph planner ["planning agent"]
    cases["writes Obligations and Cases"]
  end
  subgraph implementer ["implementing agent"]
    tests["writes each test, sees it fail, commits it before the fix"]
    gaps["reads coverage of the changed code"]
  end
  subgraph plan ["test-plan.md"]
    section["Implementation section"]
    esc["Escalations"]
  end
  subgraph judges ["testing reviewer and maintainer"]
    check["reruns the failing commit and judges each gap"]
    risk["maintainer accepts a risk"]
  end
  cases --> tests
  tests -->|"case, test, failing commit"| section
  gaps -->|"gap and how it was handled"| section
  gaps -->|"no source states the outcome"| esc
  section -.->|"read after the code"| check
  esc -.-> risk
  implementer -. "accepted risk or adequate: refused" .-x section
```

The refused edge is the decision: the implementing agent reports evidence, and
it never grades the evidence.

## Context

A test plan lists what a change must show before its code exists
(`test-plan-in-spec-folder.md`). Currently, nothing records what the
implementation did with it. The implement wrapper hands each obligation's row
and cases to the task and stops there. The testing policy requires a failing
test committed before its fix, and the only place that shows it is the branch's
commit order, which a reviewer has to reconstruct by hand.

That gap showed up in #947. A code reviewer found the tests and the code in one
commit. Splitting the commit afterward would only have shown each test failing
on a missing module, which proves nothing about the behavior it covers.

Two readers need the evidence. The post-code testing reviewer (#879) checks the
tests against the plan after the code exists, and it needs ids it can rerun,
not prose. The maintainer reads the PR and decides any risk the agent couldn't
close. Both read after the implementing agent has finished, so the evidence has
to be written down where they look.

Consuming repositories may squash a PR into one commit when they merge it. wfctl
merges with merge commits only, so the branch's commit order reaches `main`
here, but the decision ships to repositories where it doesn't.

## Direct baseline

The implementing agent summarizes its testing in the PR body's `Test Details`
section, as the PR template already asks. This needs no new section. However,
the PR body is written after the review groups run, so the post-code reviewer
has nothing to read. It also holds prose rather than commit ids, so a reader
can't check a "fails before" claim without redoing the work.

## Owns truth

The implementing agent records which test shows each case, the commit where a
new test failed, and each uncovered decision in the changed code. Nobody else
holds that information at the moment it exists. The planning agent ran before
the code, and the reviewer runs after it, so neither one saw the test fail.

The testing reviewer and the maintainer decide whether the evidence is enough.
The implementing agent shouldn't, since it would be grading its own work. A
risk the evidence leaves open is the maintainer's to accept, as the testing
policy and `test-plan-in-spec-folder.md` already say for the plan.

The sources decide the expected outcome of an uncovered decision. When none
states it, the agent escalates the gap rather than writing a test for the
behavior the code happens to have, since that test would confirm a rule the
agent invented.

## Considered

- The PR body's `Test Details` section alone, the direct baseline. We didn't
  choose it because the post-code reviewer runs before the PR body exists, and
  prose can't be rerun. The PR body still summarizes the section.
- A separate file, `test-evidence.md`, in the spec folder. It would give each
  writer its own file. We didn't choose it because a reader checks one case by
  reading its row, its test, and its failing commit together, which this would
  split across two files. `test-plan-in-spec-folder.md` also names
  `test-plan.md` as the one file for a change's testing.
- Plan case ids written into test names or docstrings. The link would travel
  with the test. We didn't choose it because it adds wfctl's plan ids to every
  consuming repository's test code, and it can't hold a failing commit or how a
  gap was handled.
- The branch's commit order as the only evidence of test-first. It needs no
  writing. We didn't choose it because a squash merge in a consuming repository
  removes it, and a reader still has to find which commit holds which test.
- A wfctl check that each recorded failing commit exists and fails. It fits
  `a-rule-is-expressed-as-a-check.md`, since the evidence is now in an artifact.
  We didn't choose it here because #872 authorizes no new gate, so it goes to a
  follow-up issue.

## Consequences

wfctl's code doesn't change. The plan contract gains an eleventh section,
`Implementation`, as its last section after `Open clarifications`. The planning
agent writes only its pending line on a new plan, and the implementing agent
fills it in.
`wfctl store specs` saves it with the rest of the plan, so it survives the
branch's removal and a squash merge.

The implementing agent records evidence on both routes, from the same
guidance. On the no-spec route, step 4 of the design passes points at it. On
the spec route, the implement wrapper does.

The post-code testing reviewer (#879) reads the section as its input. Until
#879 ships, the code review group and the maintainer read it at the PR.

A rerun of `/test-planning` after implementation keeps the section, the same
way it keeps `Assessment`.

## Log

- 2026-12-04  proposed    — #872 decides who records the implementation's test evidence and where
- 2026-12-04  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-06  superseded  — by implementation-evidence-below-planned-part
