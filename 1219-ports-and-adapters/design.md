# Boundary guidance in architecture-design

Contexts: design-method

## Problem Statement

An agent running `architecture-design` can tell whether a requirement justifies a boundary, picks the smallest one that meets it, and can show why the direct design is enough when it is.

Today, the skill asks for ranked drivers, a direct baseline, and a check that guards the decision. It doesn't say when to separate a business rule from its technology, when a dependency needs a replaceable contract, or when extensions need one. Agents skip the question or pick a pattern by name.

## Recommended Direction

Add two short passages to `wfctl/agents/skills/architecture-design/SKILL.md`. The maintainer approved this direction, the ownership below, and the marks on 2026-12-15.

**Step 3 decides whether to compare a boundary.** The agent goes through every material driver and every business invariant the change touches, not only the top-ranked driver. Each of these requirements adds an approach to compare with the direct design:

1. A rule must be decided or tested without the technology that supplies its facts. Compare functional separation. The rule takes plain facts, including "unknown" and "stale", and the caller does the I/O.
2. An external dependency must be replaceable, or tests can't run it or make it fail. Compare Ports and Adapters. The application owns the contract, and one adapter per technology translates. Source dependencies point toward the rule, as in Clean Architecture, without requiring its layers.
3. Capabilities must ship independently of the core. Compare configuration and built-in dispatch first, then an extension contract (a microkernel). The design says who versions the contract, what happens when an extension fails, and which decisions an extension can't make. A contract isn't a sandbox.

The direct design wins when it already meets the requirement, or when no driver or invariant states one. Wanting easier tests justifies functional separation, not a port. A transaction or authorization check doesn't move just to make a rule easier to test. The limit of three approaches still holds.

**Step 5 names the checks the chosen boundary calls for:**

| Boundary | Checks |
| --- | --- |
| Functional separation | The rule on its own, and its integration with the surrounding application |
| Ports and Adapters | The contract the application owns, and the adapter against the real dependency |
| Microkernel | Extension compatibility, failure behavior, and the decisions the core keeps |
| Direct design | None added. A design with no adapter needs no adapter test |

One check doesn't stand in for another, and a check nobody has run stays an assumption. `test-planning` chooses the cases, levels, and techniques.

## Behavior

What an agent recommends, before and after:

```
case                                       today                  after
─────────────────────────────────────────  ─────────────────────  ──────────────────────────────
no requirement for a boundary              may add a pattern      direct design, with the reason
a lower-ranked invariant needs a boundary  may stop at driver 1   boundary, citing the invariant
a rule needs testing apart from its I/O    may add a port         functional separation, no port
```

The "today" column is an assumption until the same cases run against the current skill.

## Boundaries and Ownership

No ownership moves, and `wfctl arch none` records that for `design-method`.

```
question                                    owner
──────────────────────────────────────────  ─────────────────────────────
what a business rule means                  model-the-domain
does a requirement justify a boundary?      architecture-design (extended)
how the code behind it is arranged          clean-code, pattern-selection
which cases, levels, and techniques         test-planning
whether a rule needs a formal model         #1079
```

The routing record `level-2-routes-by-what-is-contested` was amended by PR #1213, which merged on 2026-12-15. This change doesn't edit it.

## Software design decisions

- docs/architecture/design/1219-boundary-guidance-in-steps.md — the guidance goes in steps 3 and 5, not in a new reference file

## Marks for the #1096 draft

| Proposed addition | Mark | Reason and source |
| --- | --- | --- |
| Compare the current design with the smallest credible alternative | Retain | Matches step 3's direct baseline |
| Don't move a transaction or authorization check to make a rule testable | Retain | No neighboring skill says it |
| An isolated test or checked model doesn't prove production works | Retain | It's why step 5 names separate checks. #1079 draws the same line between a model and its implementation |
| When to consider a boundary | Revise | Covers every material driver and business invariant, not only the top-ranked driver (maintainer, 2026-12-15) |
| Separate the decision from I/O | Revise | Becomes functional separation, the first requirement in step 3 |
| Ports and Adapters, with driving and driven actors | Revise | Keeps contract ownership and translation (Cockburn, *Hexagonal Architecture*). Step 4 already draws who calls whom |
| Clean Architecture | Revise | Keeps the dependency direction and drops the layers (Martin, *The Clean Architecture*) |
| Microkernel | Revise | Configuration and built-in dispatch are compared first (Richards, *Software Architecture Patterns*) |
| A test seam can justify separation | Revise | Easier testing justifies functional separation, not a port. Unqualified, it conflicts with `pattern-selection`'s red flag on interfaces added only for mocks |
| Production and test configurations | Revise | Become the checks each chosen boundary calls for (maintainer, 2026-12-15) |
| Rule meaning and ownership | Delegate | `model-the-domain` |
| Composition and wrapper design | Delegate | `clean-code` |
| Test cases, levels, and techniques | Delegate | `test-planning` |
| Formal verification | Delegate | #1079, which recommends the lightest method that can express the property |
| The `policy-boundaries.md` reference | Reject | Two short passages cover what other skills don't |
| Settled-boundary, total-cost, and output instructions | Reject | The skill's skip rule, step 3, and step 6 already say this |
| Edits to `clean-code` and `design-levels` | Reject | No gap found. `clean-code` says a test seam can justify a wrapper, which doesn't conflict with step 3. Step 3 decides whether there is a boundary. `clean-code` arranges the code afterward and doesn't reopen that decision. If tests can't run a dependency or make it fail, step 3 compares a port |
| The wfctl evidence pilot | Reject here | A separate work package in #1096 |

## Key Assumptions to Validate

Checked:

- [x] Neighboring skills already cover wrapper design, dependency direction, assembly, and choosing test levels.
- [x] PR #1218, the #1079 research merged on 2026-12-15, changes no skill, so it doesn't conflict with this change.

Assumed:

- [ ] The added text changes what an agent recommends. Run the walkthroughs on the current skill and the changed one.
- [ ] Naming three patterns doesn't make agents use them more. The direct-design and no-port walkthroughs test this.

## MVP Scope

Two passages in one skill file, a test for each, three walkthroughs, and a release note.

## Not Doing (and Why)

- A new skill file, pipeline step, gate, or required output. The maintainer ruled these out.
- Highlighted Core, Cohesive Mechanisms, and Segregated Core. They belong to the second package of #1096.
- Test techniques and formal methods. `test-planning` and #1079 own them.
- A walkthrough of the microkernel option. Its text gets a test, but no agent exercises it here.
- A wfctl pilot or a change to PFMS.

## Open Questions

None.
