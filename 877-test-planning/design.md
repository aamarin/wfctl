# Test planning before implementation

Contexts: design-method

## Problem Statement

Every change has a written test plan before any code is written, whether or not
it goes through Spec Kit. The plan says which behaviors the change must show,
which tests show them, and which known failure families apply. Later steps
carry its obligations forward, and an independent assessor judges it.

## Recommended Direction

A new shipped skill, `test-planning`, writes `test-plan.md` in the change's
spec folder and refines it whenever its inputs change. The skill adds no
command to wfctl, no pipeline step, and no gate, and wfctl's code doesn't
change. `test-plan-in-spec-folder.md` holds the decision on where the plan
lives and who may judge it, and `877-plan-records-input-identity.md` holds how
the plan shows that an input changed.

The skill is wired into the existing steps through their wrappers and layer
skills:

1. Brainstorm seeds the plan once `design.md` is written.
2. Specify, clarify, and plan refine it.
3. Tasks gives every test task the obligation IDs it carries.
4. Analyze reports any obligation with no task or reused test, and any input
   whose identity no longer matches.
5. Decompose assigns each obligation to a sub-feature. An obligation that spans
   two sub-features goes to the one that joins them, and both issue bodies name
   it.
6. Implement compares the identities, then hands each obligation to the
   test-writing guidance from #872.
7. Plan review reads the plan as part of verification readiness and writes its
   `Assessment` section.
8. On the no-spec route, `design-passes` step 4 runs `test-planning` before the
   failing test.

## Behavior

The plan is a markdown file with a fixed set of sections. The header names the
route (spec or no-spec) and the depth (exemption claim, light, or full). The
sections are:

1. `Inputs`, a table of each input and its git blob id.
2. `Policy`, the accepted `testing-policy` records that apply, or the line
   saying none does.
3. `Obligations`, one row per behavior the change must show, with a stable ID
   (O1, O2, and so on), its source, the expected outcome, the test level, its
   disposition, and the cases that show it. An ID is never reused, and a
   withdrawn obligation stays with its reason.
4. `Cases`, one row per test, naming the obligations it shows and whether it is
   new or an existing test (`path::name`). One case can show several
   obligations, and it's listed once.
5. `Failure families`, each family from #871's catalog matched to a case, or
   marked as not applying with a reason.
6. `Escalations`, each expected behavior no source states, with who decides it.
7. `Assumptions` and `Completion criteria`.
8. `Assessment`, written only by the assessor.
9. `Open clarifications`, the place #874's capture mechanism plugs into.

The depth follows the change's risk, and three cases show the range.

A non-behavioral edit, such as a typo fix in a document only people read, gets
an exemption claim. The plan names the rule in `testing-policy.md` it relies
on, lists the existing checks that still run, and has no obligations. A change
under `wfctl/agents/` never qualifies, since agents read those files and act
on them.

A localized bug, such as a wrong exit code in one command, gets a light plan.
It has one obligation sourced from the issue, one regression case that fails
before the fix, the existing tests it reuses, and the families that match
(P1 to P4 and P7 first).

A cross-boundary feature, such as a new skill wired into four steps, gets a
full plan. It has obligations from the spec's requirements, the records, and
the policy, cases at more than one level, and every family considered. When
the spec doesn't say what should happen in a case, the plan records it under
`Escalations` with who decides it, and the agent doesn't invent the answer:

```
E1  The spec doesn't say what decompose does with an obligation no
    sub-feature delivers. Decides: maintainer. Held: decompose stops.
```

When a step that needs the plan finds no `test-plan.md`, it stops and runs
`test-planning`, and doesn't read the missing file as nothing to test.

When an input's identity no longer matches its row, the step sends the agent
back to `test-planning`. Analyze reports it as a finding, and implement stops.

## Boundaries and Ownership

The planning agent decides which obligations follow from the inputs, which
level fits each, and which existing tests it reuses.

The issue, the spec, and the accepted records decide what the expected behavior
is. The agent shouldn't fill a gap in them, since it would be inventing the
rule its own tests then confirm.

An independent assessor decides whether the plan is adequate. On the spec
route that's `plan-review`, and #878 adds a pre-code assessment for both
routes. Until #878 ships, a no-spec plan's `Assessment` reads as pending, and
the code review group and the maintainer judge the plan at the PR.

## Software design decisions

- docs/architecture/design/877-plan-records-input-identity.md — the plan stores a git blob id for each input, and each later step compares it before using the plan

## Level 3: checked and assumed

| Checked | Assumed |
| --- | --- |
| `cat <path> \| git hash-object --stdin` prints the same blob id as `git rev-parse HEAD:<path>` | A byte change to an input is a fair signal to look at the plan again |
| The worktree guard allows the piped hash on the spec folder and refuses `git hash-object <path>` | `wfctl issue content` prints the same text until someone edits the issue's title or body |
| A sub-feature branch resolves to its parent's spec folder through `delivery.md` | Agents follow a wrapper section that names the skill and its file |
| `wfctl store specs` saves every file in the spec folder | |

## Key Assumptions to Validate

- [ ] The three cases produce plans of the depth their risk calls for. Test it
      by running the skill on each and reading the plans.
- [ ] A missing expected behavior is escalated, not invented. Test it with the
      cross-boundary case, whose spec leaves one gap on purpose.
- [ ] A changed input is detected. Test it by editing a spec after its plan is
      written and running analyze.
- [ ] A spanning obligation survives decompose. Test it with the
      cross-boundary case split into two sub-features.

## MVP Scope

In scope:

1. `wfctl/agents/skills/test-planning/` with `SKILL.md`, a reference for the
   plan contract, a reference for test design techniques and the failure
   families, and three examples drawn from real wfctl changes.
2. The `/test-planning` command wrapper.
3. Sections in the brainstorm layer, the specify, clarify, plan, tasks,
   analyze, decompose, and implement wrappers, `plan-review`, and
   `design-passes` that run or read the plan.
4. The two records above, proposed for acceptance.
5. A release note.

## Not Doing (and Why)

- A wfctl command that checks the plan. #877 leaves enforcement to design
  review, and a follow-up issue proposes the check once the format has been
  tried.
- A new pipeline step or a schema wfctl enforces. #623 and #877 rule both out.
- The capture mechanism for clarifications. That's #874, and the plan only
  names where it plugs in.
- Guidance on writing the tests. That's #872, and the plan only hands
  obligations to it.
- Edits to the Spec Kit-derived `SKILL.md` files. The next upstream pull would
  revert them, so the wrappers carry the changes.

## Open Questions

- Whether the maintainer wants the follow-up issue for a wfctl check on the
  plan's inputs table.
