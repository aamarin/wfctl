# Contract: `test-plan.md`

This is the shape every test plan takes. The skill ships it as
`references/plan-contract.md`. It's guidance an agent follows and a reviewer
reads, and wfctl's code doesn't parse it (FR-019).

## Header

```markdown
# Test plan: <feature or change title>

Route: spec | no-spec
Depth: exemption claim | light | full
```

The depth follows FR-002:

1. `exemption claim` only when `testing-policy.md`'s exemption applies. A
   change under `wfctl/agents/` never qualifies.
2. Otherwise `full` on the spec route and `light` on the no-spec route.

A plan may go deeper than its route calls for, and never shallower.

## Sections

The ten sections appear in this order, each as a `##` heading. A light plan or
an exemption claim writes "None." under a section with nothing in it, and keeps
the heading.

### Inputs

```markdown
| Input | Identity |
| --- | --- |
| spec.md | 3f1c… |
| issue #877 | 691d844c… |
| docs/architecture/testing-policy.md | a07e… |
```

Each identity is `cat <path> | git hash-object --stdin` for a file, or
`wfctl issue content <n> | git hash-object --stdin` for the issue. Every step that
refines or reads the plan recomputes each row first. A mismatch sends the agent
to `test-planning`.

### Policy

The accepted testing policy records that apply, by path, or the line "No
accepted testing policy applies; the existing rules apply and no exemption is
assumed."

An exemption claim names the rule it relies on here and lists the existing
checks that still run, such as `uv run pytest -q`.

### Obligations

```markdown
| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-012 | Analyze reports an obligation with no task as HIGH | walkthrough | planned | C3 |
| O2 | FR-008 | No plan under wfctl/agents/ claims the exemption | unit | planned | C1 |
| O3 | issue #699 | A key containing `$(…)` is quoted | unit | withdrawn (merged into O1) | — |
```

An ID is never reused or renumbered. A withdrawn obligation keeps its row with
the reason. `accepted risk` names the person and where they accepted it, such
as an issue comment, and only a person gives it.

### Cases

```markdown
| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: plan for a wfctl/agents/ change has no exemption | O2 | |
| C2 | tests/test_session_report.py::test_pointer_key_is_quoted | O1 | yes |
| C3 | walkthrough: drop a task, run analyze | O1, O4 | |
```

A case that shows several obligations is one row naming all of them.

### Failure families

```markdown
| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4 |
| P2 silence reads as success | C5 |
| P8 second host behaves like the first | no: the change runs on one host |
```

One row for each of P1 to P11 and each family the testing policy adds. A light
plan starts with P1 to P4 and P7, and still gives the rest a row.

### Escalations

```markdown
- E1  The spec doesn't say what decompose does with an obligation no
      sub-feature delivers. Decides: maintainer. Held: decompose stops.
```

Each expected behavior no input states. No obligation states an outcome for an
escalated gap.

### Assumptions

What the plan relies on that it didn't check, one bullet each.

### Completion criteria

What has to be true for the plan's obligations to count as met, such as every
`planned` case passing and every escalation answered.

### Assessment

Written only by the assessor. Plan review writes it on the spec route as a
verdict, `adequate` or `gaps`, and one bullet per gap. On the no-spec route it
reads "Pending: no assessor runs before code on this route (#878)."

### Open clarifications

Questions raised while planning that a person still has to answer. #874's
capture mechanism writes here once it ships. Until then the agent lists each
question with where it was asked.

## How each step uses the plan

| Step | What it does |
| --- | --- |
| brainstorm | Seeds the plan once `design.md` is written |
| specify, clarify, plan | Recompute the identities and refine the plan |
| plan review | Writes `Assessment` |
| tasks | Puts the obligation IDs each test task carries in its line, as `[O1, O4]` |
| analyze | Reports, as HIGH, an obligation with no task or reused test, and an input whose identity doesn't match |
| decompose | Assigns each obligation to one sub-feature, gives a spanning one to the sub-feature that joins them and names it in both issue bodies, and stops on one no sub-feature delivers |
| implement | Recomputes the identities, stops on a mismatch, and hands each obligation to the test-writing guidance (#872) |
| design passes, step 4 | Runs `test-planning` before the failing test on the no-spec route |

A step that needs the plan and finds no `test-plan.md` stops and runs
`test-planning`. It doesn't read the missing file as nothing to test.
