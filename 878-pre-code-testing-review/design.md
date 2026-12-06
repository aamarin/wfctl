# Pre-code testing review

Contexts: design-method

Mode: written under `auto_approve: true`. Every gate below is answered in the
form `design-levels` gives it, and the maintainer reviews the answers at the PR.

## Problem Statement

Every change's test plan is read by an independent testing reviewer before any
code is written, on both routes. The reviewer reports what the plan lacks
against the change's sources and the testing policy, and the existing gates act
on what it reports.

Currently, the spec route judges the test plan only through the plan review's
verification lens, and the no-spec route has no assessor at all, so its plan's
`Assessment` reads "Pending: no assessor runs before code on this route
(#878)". A missing case on the no-spec route is first found by a reviewer
reading code that was written without it.

## Recommended Direction

Add a shared `testing-review` skill with a pre-code mode, and have the two
existing pre-code points run it in a fresh context. The skill reads the test
plan, its inputs, and the testing policy, and writes `testing-review.md` in the
spec folder and the plan's `Assessment` section. It edits nothing it reviews.

On the spec route, `/plan-review` runs the testing reviewer before the plan
review method. The plan review then carries each open testing finding into
`plan-review.md` at the same priority, so its BLOCKER count, revise mode, review
cap, and plan walkthrough decide what happens next, as they do today. On the
no-spec route, step 4 of the design passes runs the reviewer after
`/test-planning` and before the failing test. An open BLOCKER sends the plan back
to `/test-planning` once, and a BLOCKER still open after the reassessment stops
the change before code and goes to the person who decides it.

The skill has one section both modes use (inputs and their identities, the
finding fields, the dispositions, and the authority limits) and one section per
mode. This branch writes the shared section and the pre-code mode. #879 adds the
post-code mode after this branch merges, and #880 supplies the mutation
evidence the post-code mode reads.

## Level 1: behavior

The states a reader meets, each with the text it renders, judged true or false
in that state.

The test plan's `Assessment`, spec route, before any review:

```
## Assessment

Pending: plan review hasn't assessed this plan yet.
```

True. Unchanged from #877.

The test plan's `Assessment`, no-spec route, before the testing reviewer runs:

```
## Assessment

Pending: the testing review hasn't assessed this plan yet.
```

True once this branch ships. The old line named #878 as the missing assessor,
which would be false after it merges.

After a review that left no open finding about the test plan:

```
## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) 21b3195d… on 2026-12-06T14:02Z
```

True only for the planned part it names. `adequate` means the reviewer found
no gap. It doesn't mean the tests pass or the plan is complete, and the report
says so in its scope.

After a review with open findings:

```
## Assessment

Verdict: gaps

- TR-001 (BLOCKER) O3 states an outcome no source gives; escalated to the maintainer.
- TR-002 (MAJOR) P2 "silence reads as success" is marked `no` with no reason.

Reviewed: test-plan.md (planned part) 21b3195d… on 2026-12-06T14:02Z
```

True. Each bullet carries its ID, so `plan-review.md` and the PR body can cite
it. The `Reviewed` line is the last line, and the report is always
`testing-review.md` beside the plan.

An exemption claim the policy doesn't allow, such as a change under
`wfctl/agents/` claiming the no-behavior exemption:

```
- TR-001 (BLOCKER) The plan claims the testing policy's exemption, and the
  change edits wfctl/agents/, which the policy says never qualifies. Decides:
  maintainer.
```

True. The reviewer reports the claim and doesn't grant or refuse it, since only
the maintainer can authorize an exception.

The plan refined after its assessment: a step recomputes the planned part's
identity and finds that it differs from the `Reviewed` line.

```
⚠ test-plan.md changed since its assessment (reviewed 21b3195d…, now 7a90c2e1…).
  Run /plan-review.                        (spec route)
  Run the testing review again.            (no-spec route, design passes step 4)
```

The agent reports this in its own words. wfctl prints nothing new, since wfctl
doesn't read the test plan. True on both routes.

A review that couldn't run because `test-plan.md` is missing: the host runs
`/test-planning` first, as the contract says, so the reviewer doesn't meet this
state. If the file is still missing, the report says the review didn't run, and
`Assessment` stays pending.

### Level-3 consequences of level 1

1. The `Reviewed` line needs an identity that the review's own write and the
   later `Implementation` write don't change. This is the planned-part identity
   in the level-3 record.
2. The no-spec pending line changes, so `plan-contract.md` and `design-passes`
   change with it, and every test that pins the old line follows.
3. Finding IDs are `TR-NNN` and stay the same across reassessments, so the plan
   review's `PR-NNN` findings can name the `TR` finding they carry.

## Level 2: boundaries

`docs/architecture/pre-code-testing-review.md` decides who judges a test plan
before code, how its findings reach the existing gates, and who holds the
authority it doesn't have. The agent accepted it under auto-approve, and the
maintainer reviews that at the PR.

The method was `architecture-design`, because no business term is doing two
jobs here. The drivers were independence from the planning agent, one gate per
route, and the same assessment on both routes. The baseline (plan review's lens
alone, no-spec pending) lost on the second and third drivers.

The testing policy's exemption flow (`testing-policy.md`) keeps every step. The
change adds an earlier reader, and it doesn't loosen or tighten a security
control. The reviewer keeps no action with a person that wasn't already there,
and it keeps out no untrusted input, so no threat model applies.

## Level 3: structure

| Checked | Assumed |
| --- | --- |
| `plan-review` writes `Assessment` today from findings that cite `test-plan.md` (`commands/plan-review.md` §5.6) | The plan review reviewer carries each `TR` finding without regrading it, as the method's synthesis rules already ask |
| `plan-review`'s input check leaves out `test-plan.md` and names #912 (`commands/plan-review.md` §1) | A plan's sections keep the contract's order, so the planned part holds every obligation |
| Design passes step 4 says the `Assessment` stays pending until #878 (`design-passes/SKILL.md`) | A fresh-context subagent is available where Claude Code runs, as `plan-review` §6 already assumes |
| `test-plan-in-spec-folder.md` names #878 as the assessor for both routes, so no accepted record is contradicted | |
| `cat <path> \| sed … \| git hash-object --stdin` passes the worktree guard on a spec-folder file, and `sed <path>` doesn't (tried) | |
| The scan file's coverage rows are listed in `commands/plan-review.md` §7 | Adding a coverage row breaks no reader, since wfctl reads only that a row has a status |

The structural choice that weighed alternatives is the identity of the plan
part the reviewer judged, recorded below. The skill's layout (one shared section
and one section per mode) was set by #623 and the coordination with #879, and
no alternative was weighed.

## Software design decisions

- docs/architecture/design/878-assessment-names-planned-part.md — the `Assessment` names the identity of the plan above `## Assessment`, so later writers don't make it stale

## Boundaries and Ownership

1. The testing reviewer decides which gaps the plan has. The planning agent
   can't, since it would be grading its own work.
2. The sources decide expected behavior. The reviewer reports an outcome no
   source states and names who decides it.
3. The maintainer authorizes exceptions and accepts risk. The reviewer checks a
   claimed exemption against the policy's conditions and escalates a claim that
   doesn't meet them.
4. The plan review's BLOCKER count decides whether a spec-route plan goes on to
   tasks. Step 4 of the design passes decides whether a no-spec change goes on
   to code. `testing-review.md` existing proves nothing on its own.

## Key Assumptions to Validate

1. A fresh reviewer finds a deliberately missing case in a plan, such as a bug
   fix with no regression case. Validate with a walkthrough on a seeded plan.
2. Proportionate depth holds: an exemption-claim plan gets a short claim check
   and no rubric run. Validate with the non-behavioral example plan.
3. A refinement after the assessment is detected on both routes. Validate by
   editing a plan's obligations after an assessment.

## MVP Scope

1. `wfctl/agents/skills/testing-review/` with `SKILL.md` (shared section,
   pre-code mode, a placeholder heading for the post-code mode) and references
   for the pre-code rubric and the report format, with examples drawn from
   #877's three example plans.
2. `/plan-review` runs the testing reviewer first and carries its findings; a
   `Testing adequacy` coverage row in the scan file; `Assessment` written from
   the testing report; `test-plan.md` back in the input check by its planned
   part.
3. Design passes step 4 runs the testing reviewer, with one reassessment and a
   stop on an open BLOCKER.
4. `plan-contract.md`: the new no-spec pending line, the `Reviewed` line's
   identity, and the step table rows that recompute it. Implement's wrapper
   stops on a stale `Assessment`.
5. Tests that pin the skill's presence and cross-references, and the new pending
   line, and a release note.

## Not Doing (and Why)

1. A wfctl check that reads the `Reviewed` line. The test plan is read only by
   agents today, and #912 tracks the check.
2. The post-code mode. #879 adds it to the same file after this branch merges.
3. Isolated mutation or exploratory execution. #880 designs it, and a pre-code
   review reads no code.
4. The no-spec answer check from #681. The reviewer reads the no-spec reason as
   an input and reports a contradiction it finds, and #681 can add its three
   questions to the same run.
5. A shared discovery entry point for both routes. #875 designs it, and this
   branch runs at the point each route already plans its tests.
6. A new pipeline step or a new review group for pre-code. #878 rules out a
   parallel approval process.

Variations set aside while refining:

1. A fourth lens inside the plan review method. It has no host on the no-spec
   route.
2. A testing review group on the review panel for pre-code. The panel reviews
   commits, and before code there are none.
3. Reassessing on the no-spec route until clear. A finding one refinement can't
   fix is usually a person's to decide.

## Open Questions

None that block the spec. The two below are answered here from the tracker and
the records, and the basis is given so the maintainer can disagree at the PR:

1. Whether the no-spec reviewer runs attended too. Yes, because #623 asks for an
   assessment of every change, and the cost on a light plan is one short
   report.
2. How many reassessments the no-spec route allows. One, because a no-spec
   change is small and the stop is cheap. The plan review's own cap still
   governs the spec route.
