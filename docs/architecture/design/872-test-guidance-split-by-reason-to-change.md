---
status: proposed
governs: design-method
---

# Test-writing guidance is split by reason to change

## Context

An agent implementing a change needs two kinds of guidance to turn a test plan
into tests. The first is test craft that holds in any repository and any
language: which level a test belongs at, what it asserts, when to use a test
double, and how to keep it isolated and deterministic. The second is the
workflow tied to wfctl's test plan: committing each failing test before its fix,
checking that it failed for the right reason, reusing the tests the plan names,
analyzing coverage gaps, and writing the plan's `Implementation` section
(`implementation-evidence-in-test-plan.md`).

Both routes need the guidance. The spec route reaches it through
`/speckit.implement`, and the no-spec route through step 4 of the design
passes. #623 rules out a new skill, since `clean-code` and the existing
test-first guidance already cover part of this. This record decides where each
kind of guidance lives.

## Verified

- `clean-code/references/tests.md` already covers what a test proves,
  desirable properties, what's worth covering, and coupling to implementation
  detail. `code-review` reads `clean-code` for its readability pass, and
  `design-levels` routes level 3 and level 4 there.
- `clean-code` is wfctl's own text. `NOTICES.md` lists no upstream for it, so
  editing it isn't reverted by an upstream pull.
- `speckit-implement/SKILL.md` is Spec Kit-derived, so guidance for the spec
  route goes in the wrapper, `commands/speckit.implement.md`, as #364 decided
  for its other sections.
- The wrapper's test section names #872 as pending and hands on only the
  obligation's row and cases.
- `test-planning/references/plan-contract.md` defines the plan's sections and
  what each step does with the plan. The implement row and the design passes
  row point at it.

## Assumed

- An agent reads a reference the wrapper names before writing the first test,
  the same way it reads `plan-contract.md` today. The walkthrough on this
  branch checks it.
- Test craft changes less often than the plan contract. The plan contract
  changed six times during #877, and `clean-code/references/tests.md` hasn't
  changed since it shipped.

## Direct baseline

Each route's own text carries the guidance: the implement wrapper's test
section on the spec route, and step 4 of the design passes on the no-spec
route. This needs no new file. However, the two copies drift apart, which is
the problem the design passes avoid by having "each pass call the skill that
already does that work, so changing a pass means editing one place".

## Decision

Test craft that doesn't depend on wfctl goes into
`clean-code/references/tests.md`: choosing the lowest sufficient level,
deriving assertions from the sources, preferring real dependencies to test
doubles, isolation and determinism, and coverage as a diagnostic rather than a
target.

The workflow that depends on the test plan goes into a new reference,
`test-planning/references/implementing-the-plan.md`: the order of commits,
what counts as failing for the right reason, reused and changed tests, the gap
analysis, and the `Implementation` section. It links to the craft reference
rather than repeating it.

The implement wrapper and step 4 of the design passes each point at
`implementing-the-plan.md`, and keep only what is specific to their route.

## Diagram

```
          baseline                                   decision

  speckit.implement.md ── holds ──► workflow     speckit.implement.md ──┐
                       └─ holds ──► craft                               ├─► implementing-the-plan.md ──► clean-code tests.md
  design-passes step 4 ── holds ──► workflow     design-passes step 4 ──┘        (workflow)                 (craft)
                       └─ holds ──► craft                                                                     ▲
  code-review ─────────────────────► clean-code tests.md (craft, partial)    code-review ─────────────────────┘
```

A change to the plan contract touches two route texts in the baseline and one
reference in the decision. A change to test craft touches three places in the
baseline and one in the decision, and `code-review` reads the same craft the
implementer followed.

## Considered

- Both kinds of guidance in one new reference beside the plan contract. An
  implementer would read one file. We didn't choose it because `code-review`
  also needs the craft, and it would then read a planning skill's reference,
  or `clean-code` would keep an older copy beside it.
- Everything inline in the implement wrapper and the design passes, the
  direct baseline. We didn't choose it because the two copies would drift.
- A new skill for writing tests. We didn't choose it because #623 rules it
  out, and its content would overlap `clean-code` and `test-planning`.

## Consequences

`clean-code/references/tests.md` grows by a few sections and stays free of
wfctl's plan vocabulary, since every repository that loads `clean-code` reads
it. `test-planning` gains a reference that its own steps don't use, which the
skill's front page says so the planning agent doesn't follow it.

## Verification

- Install the skills on this branch and confirm the implement wrapper and
  step 4 of the design passes both send the agent to `implementing-the-plan.md`.
  This branch writes its own tests while that reference is still a stub, so
  the check is the routing, not an agent reading it first.
- Confirm `implementing-the-plan.md` and the design passes don't restate a rule
  from `clean-code/references/tests.md`.

## Log

- 2026-12-04  proposed  — #872 decides where test-writing guidance lives
