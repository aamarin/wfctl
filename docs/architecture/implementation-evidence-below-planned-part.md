---
status: accepted
diagram: data-flow
governs: design-method
supersedes: implementation-evidence-in-test-plan
---

# The implementer records its test evidence below the reviewed plan

## Decision

The implementing agent records what it built against the test plan in a
section of `test-plan.md` called `Implementation`. The section links each case
to the test that shows it, names the commit where each new test failed before
its fix and the line it failed with, and lists every uncovered decision in the
changed code with how it was handled. Only the implementing agent writes the
section, on both routes, and the post-code testing reviewer and the maintainer
judge it.

The agent never writes `accepted risk` and never calls its own tests adequate.
Everything it records once the code exists stays in `Implementation`, below the
part of the plan the testing review recorded:

1. A supplemental case is a row in `Case evidence`, not in `Cases`. Its id
   comes after the highest id in both tables.
2. An uncovered decision whose expected outcome no source states is written in
   its `Gaps` row with who decides it, not in the plan's `Escalations`. The row
   stays open until the person its `Decides` names, or the maintainer,
   answers it, the same as an `Escalations` entry.
   Filing an issue tracks the question, but it doesn't answer it.
3. A case or walkthrough that wasn't run says why in its own row, and names
   who decides, rather than adding an `Escalations` entry.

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
    planned["planned part, recorded by the testing review"]
    section["Implementation section"]
  end
  subgraph judges ["testing reviewer and maintainer"]
    check["reruns the failing commit and judges each gap"]
    risk["maintainer accepts a risk"]
  end
  cases --> planned
  planned --> tests
  tests -->|"case, test, failing commit"| section
  gaps -->|"gap, supplemental case, or open question"| section
  section -.->|"read after the code"| check
  section -.->|"open question"| risk
  implementer -. "accepted risk or adequate: refused" .-x section
  gaps -. "after the code: refused" .-x planned
```

The two refused edges are the decision. The implementing agent reports
evidence and never grades it, and nothing it finds after the code changes the
part of the plan the testing review recorded.

## Context

This revision changes one thing in `implementation-evidence-in-test-plan`.
That record sent the gap analysis's escalations to the plan's `Escalations`,
and the plan contract put its supplemental cases in `Cases`. Both sit above
`## Assessment`. #878 gave the testing review an identity for the plan's text
above that heading, the planned part (`design/878-assessment-names-planned-part.md`),
and implement checks it whenever it's re-entered. As a result, the next wave of
a decomposed feature, which shares its parent's plan, and an implement run
reopened by a new task each read the gap analysis's rows as a refinement nobody
reviewed. Each one then spent a `/plan-review` round on finished code, as the
code review group found on #878. The rest of the context below is unchanged.

A test plan lists what a change must show before its code exists
(`test-plan-in-spec-folder.md`). Before #872, nothing recorded what the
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
- Keeping the rows in `Cases` and `Escalations`, and running implement's last
  planned part check before the gap analysis. This was the first fix on #878.
  We didn't choose it because the check also runs when implement is
  re-entered, after a task reopens the step or in the next wave, and those
  runs come after the gap analysis.
- Letting implement go on past a mismatch once it has a completion record. It
  keeps the rows where they were. We didn't choose it because a refinement
  made after the code would then get through with no review.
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

A person looking for a change's open questions reads both `Escalations` and
the `escalated:` rows of `Gaps`. The PR body's section for limitations and
decisions names each open `Gaps` row, so the maintainer sees it at the PR. The post-code testing reviewer
(#879) finds a supplemental case's obligation in its `Case evidence` row,
since the case has no row in `Cases`.

## Log

- 2026-12-06  proposed    — #878 keeps the evidence written after the code below the planned part
- 2026-12-06  accepted    — approved at the permission prompt
- 2026-12-08  amended     — a filed issue no longer answers an escalated row, only a person does (PR #1030 review)
- 2026-12-08  amended     — only the person the row's `Decides` names, or the maintainer, answers an escalated row (PR #1030 review)
- 2026-12-08  accepted    — approved at the permission prompt
- 2026-12-10  amended     — the PR template renamed its sections, and an open gap row now goes under limitations and decisions (#1109)
- 2026-12-10  accepted    — approved at the permission prompt
