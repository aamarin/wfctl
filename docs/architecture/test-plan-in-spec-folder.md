---
status: accepted
diagram: data-flow
governs: design-method
---

# Each change keeps its test plan in its spec folder

## Decision

Every change records its testing obligations in one file, `test-plan.md`, in
the spec folder that `wfctl feature-paths` names, before any code is written.
This holds for both routes. A change through the spec pipeline has the folder
already, and a change that skips Spec Kit has it too, since `wfctl spec none`
writes its answer there. A sub-feature branch created by decompose resolves to
its parent's folder through `delivery.md`, so it reads the same plan.

The `test-planning` skill writes the plan and refines it at each step that
changes its inputs. The plan's depth follows the change's risk. A non-behavioral
edit gets a few lines that claim the testing policy's exemption, while a
cross-boundary feature gets obligations, cases, and the failure families that
match it. The plan's readers are the steps that carry obligations forward
(tasks, analyze, and decompose), the test-writing guidance from #872, and an
independent assessor. That assessor, never the planning agent, writes the
plan's `Assessment` section. When a step that needs the plan finds no file, it stops
and runs `test-planning` rather than reading the missing file as nothing to
test.

## Boundary

![The planning agent writes the test plan, but only the assessor judges it and only the sources set expected behavior](drawings/test-plan-in-spec-folder-data-flow.svg)

The planning agent can neither approve its own plan nor supply an expected
behavior that no source states. Both red edges are refusals.

## Context

The testing methodology accepted on #623 says a change's testing obligations
are planned before the code, whether or not the change uses Spec Kit. Package B
of that epic, #877, asks where that plan lives, how a later step finds it, and
who may judge it. The issue leaves the exact location and routing to design
review and rules out a new pipeline stage and a universal schema.

Currently, the obligation to test is spread across three places. `design-passes`
step 4 asks for a failing test before the fix, the tasks template asks for test
tasks per user story, and the accepted `testing-policy` record sets the rules.
None of them records which behaviors a change must show, which existing tests
already cover them, or why a family of past defects doesn't apply. As a result,
a reviewer can't tell an omitted test from one that was never needed, and the
test-writing guidance in #872 and the assessment in #878 have nothing to read.

## Direct baseline

Each step keeps planning tests the way it does today. Spec changes list test
tasks in `tasks.md`, and a no-spec change states its test in the commit and the
PR's `Test Details`. This needs no new file. However, `tasks.md` exists only on
the spec route and is regenerated whole by `/speckit.tasks`, so it can't carry
obligations from brainstorm forward. The PR body is written after the code,
which is too late to plan anything.

## Owns truth

The planning agent decides which obligations follow from the inputs, which test
level fits each, and which existing tests it reuses. Nobody else holds the
inputs together at that moment, and the plan is where the reasoning is
recorded.

The issue, the spec, and the accepted records are the sources that decide what
the expected behavior is. The agent shouldn't fill a gap in them, since it would be inventing the
rule its own tests then confirm. A missing expected behavior goes in the plan's
`Escalations` section with who decides it.

An independent assessor decides whether the plan is adequate. On the spec route
that is `plan-review`, which already reads the plan's inputs with a fresh
context, and #878 adds a pre-code assessment for both routes. The planning agent
shouldn't judge its own plan, since it would be grading its own work.

## Considered

- A section in `tasks.md`. We didn't choose it because a no-spec change has no
  `tasks.md`, and `/speckit.tasks` rewrites the file whole, which loses any
  obligation written before it.
- The PR body. It's what the reviewer reads, and `Test Details` already exists.
  We didn't choose it as the plan's home because the body is written after the
  code. The PR body still summarizes the plan, as `Test Details` asks.
- A file committed under `docs/`. The PR would carry it. We didn't choose it
  because the plan is a design input like `spec.md` and `plan.md`, which live in
  the spec folder and reach `specs-trunk` through `wfctl store specs`. A copy in
  the repository would go stale beside them.
- The state directory that `wfctl state-dir` prints. We didn't choose it because
  it lives on one machine and holds session state, while the plan has to
  survive the branch and reach the reviewer.
- A plan schema that wfctl checks, with a new step in `wfctl status`. We didn't
  choose it because #623 and #877 both rule out a new stage and a universal
  schema before the plan's shape has been tried. `877-plan-records-input-identity`
  in `design/` keeps the inputs table regular enough for a later check.

## Consequences

wfctl's code doesn't change. The skill, its command, and the wrapper sections
that refine and read the plan carry the whole decision, and the existing checks
stay in force.

`wfctl store specs` saves the plan with the rest of the spec folder, so it
survives the branch's removal.

A sub-feature branch reads its parent's plan. Decompose assigns each obligation
to the sub-feature that delivers it, and an obligation that spans two
sub-features goes to the one that joins them, named in both issue bodies.

Until #878 ships, a no-spec change has no pre-code assessor. Its plan's
`Assessment` section reads as pending, and the code review group and the
maintainer judge the plan at the PR.

## Log

- 2026-12-01  proposed    — #877 decides where a change's test plan lives and who may judge it
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/test-plan-in-spec-folder-data-flow.svg sha256:a0b9765d4be4
