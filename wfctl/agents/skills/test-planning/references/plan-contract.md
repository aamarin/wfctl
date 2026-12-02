# The test plan's shape

Every test plan is one file, `test-plan.md`, in the folder `wfctl
feature-paths` prints as `FEATURE_DIR`. This page gives its header, its ten
sections in order, and what each pipeline step does with it. It's guidance an
agent follows and a reviewer reads. wfctl's code doesn't parse the plan.

## Header

```markdown
# Test plan: <feature or change title>

Route: spec | no-spec
Depth: exemption claim | light | full
```

The route is `no-spec` when `wfctl spec none` recorded that the change needs
no spec, and `spec` otherwise. The depth follows from the route and the
repository's testing policy:

1. `exemption claim` only when an accepted testing policy grants an exemption
   and the change meets its conditions. A policy can rule out parts of the
   code, and a change there never claims the exemption.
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
| spec.md | 3f1c9e… |
| issue #42 | 691d84… |
| docs/architecture/testing-policy.md | a07e51… |
```

One row for each file or issue the plan was derived from. A file is written
relative to the spec folder when it's there, such as `spec.md` or
`contracts/cli.md`, and relative to the repository root otherwise, such as
`README.md` or `docs/architecture/testing-policy.md`. Every file row is looked
up in the spec folder first and then under the repository root, as
`/plan-review` does for its own inputs. An issue is written `issue #<n>`.

A file the change will edit gets no row, since the plan states what that file
must do and isn't derived from it. Implement recomputes the rows once the code
is written, so a row for an edited file always mismatches and sends a finished
change back to `/test-planning`. `plan-review.md` gets no row either, since
each review replaces it, and the open findings it holds reach the plan when
`/plan-review` runs this skill to fix them.

Each identity is a git blob id:

1. For a file, `cat <path> | git hash-object --stdin`, run from the repository
   root, with the spec folder's path written out for a file there. The pipe
   prints a hash even when `cat` finds no file, so read `cat`'s error, not the
   hash, to tell whether the file is there before trying the repository root.
2. For an issue, `wfctl issue content <n> | git hash-object --stdin`. The
   `content` verb prints the issue's title and body and nothing else. When the
   lookup fails, the pipe still prints the empty input's hash, so read
   `wfctl issue content`'s output, not the hash. An error, or a line saying
   the tracker doesn't support `content`, is a failed lookup. A failed lookup
   stops the step. Report it, and record no identity for that row,
   since a refinement can't read an issue the lookup couldn't reach. Don't
   hash `wfctl issue view` instead, because it prints links, labels, and the
   comment count, which change while the issue's text stays the same.

For a file, the first command prints the same id as `/plan-review` records
for its own inputs, since it hashes them the same way.

Every step that refines or reads the plan recomputes each row first. A row
whose id differs means that input changed after the plan was written, and the
step sends the agent to `/test-planning` to refine it. The issue's id changes
only when someone edits its title or body. A new comment, a label, a project
board move, or a linked issue leaves the id the same. A decision made in a
comment reaches the plan once it's written into the issue body or the spec.

A planning file in the spec folder with no row counts as changed. The planning
files are `design.md`, `spec.md`, `plan.md`, `research.md`, `data-model.md`,
`quickstart.md`, and each file under `contracts/`, wherever they exist. For
example, a `contracts/` file added after the plan was written has no row, so
the step sends the agent to `/test-planning`, which adds one. The issue and the
records are checked only through the rows the plan already has, since which
records apply is a judgment, and a sub-feature branch reads its parent's plan,
which names the parent's issue.

### Policy

The accepted testing policy records that apply, by path, or the line "No
accepted testing policy applies; the existing rules apply and no exemption is
assumed."

An exemption claim names the rule it relies on here and lists the existing
checks that still run, such as the test suite and the linters.

### Obligations

```markdown
| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-012 | Analyze reports an obligation with no task as HIGH | walkthrough | planned | C3 |
| O2 | FR-008 | A plan for a change the policy rules out has no exemption | unit | planned | C1 |
| O3 | issue #42 | A key containing `$(…)` is quoted | unit | withdrawn (merged into O1) | — |
```

1. **ID**: `O1`, `O2`, and so on. An ID is never reused, and a rerun never
   renumbers one.
2. **Source**: the requirement, record, policy rule, or issue that states the
   behavior.
3. **Expected outcome**: what a test observes. A source states it, never the
   agent.
4. **Level**: `unit`, `integration`, `end-to-end`, or `walkthrough` for a skill
   a person exercises.
5. **Disposition**: `planned`, `reused`, `exemption claimed`, `escalated`,
   `accepted risk (<person>, <where>)`, or `withdrawn (<reason>)`. A withdrawn
   obligation keeps its row with the reason. Only a person gives `accepted
   risk`, and the row names them and where they accepted it, such as an issue
   comment.
6. **Cases**: the case IDs that show it, or the reason it has none.

### Cases

```markdown
| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: plan for a change the policy rules out has no exemption | O2 | |
| C2 | tests/test_session_report.py::test_pointer_key_is_quoted | O1 | yes |
| C3 | walkthrough: drop a task, run analyze | O1, O4 | |
```

A case is one test, new or existing. `Test` is `new: <what it does>` or an
existing test as `path::name`. A case that shows several obligations is one row
naming all of them. `Fails before` is `yes` for a regression case, which fails
on the code before the change, and blank otherwise. Case IDs follow the same
rule as obligation IDs.

### Failure families

```markdown
| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4 |
| P2 silence reads as success | C5 |
| P8 second host behaves like the first | no: the change runs on one host |
```

One row for each of P1 to P11 in `techniques-and-families.md`, and one for
each family an accepted testing policy adds. `Applies` names the case that
guards against the family, or says `no` with the reason. A light plan
considers P1 to P4 and P7 first, and still gives the rest a row.

### Escalations

```markdown
- E1  The spec doesn't say what decompose does with an obligation no
      sub-feature delivers. Decides: maintainer. Held: decompose stops.
```

Each expected behavior that no input states, with who decides it and what the
plan does until then. No obligation states an outcome for an escalated gap,
since the agent would be inventing the rule its own tests then confirm.

### Assumptions

What the plan relies on that it didn't check, one bullet each.

### Completion criteria

What has to be true for the plan's obligations to count as met, such as every
`planned` case passing and every escalation answered.

### Assessment

Only the assessor writes this section. The planning agent never does, since
it would be judging its own plan.

1. On the spec route, the `/plan-review` command writes it from the review's
   findings: `adequate`, or `gaps` with one bullet per finding about the test
   plan, and a line naming the plan and time it reviewed. Until the first
   review, it reads "Pending: plan review hasn't assessed this plan yet."
2. On the no-spec route, it reads "Pending: no assessor runs before code on
   this route (#878)."

A new plan starts with its route's pending line.

### Open clarifications

Questions raised while planning that a person still has to answer, each with
where it was asked. #874's capture mechanism writes here once it ships.

## How each step uses the plan

| Step | What it does |
| --- | --- |
| brainstorm | Seeds the plan once `design.md` is written |
| specify, clarify, plan | Recompute the identities and refine the plan |
| `/plan-review` | Recomputes the identities, refines the plan on a mismatch or a planning file with no row, then reads it as an input and writes `Assessment` |
| tasks | Recomputes the identities, refines the plan on a mismatch or a planning file with no row, then puts the obligation IDs each test task carries in its line, as `[O1, O4]` |
| analyze | Reports, as HIGH, a `planned` obligation with no task, and an input whose identity doesn't match or that has no row |
| decompose | Recomputes the identities, refines the plan on a mismatch or a planning file with no row, then assigns each `planned` obligation to one sub-feature, gives a spanning one to the sub-feature that joins them and names it in both issue bodies, and stops on one no sub-feature delivers |
| implement | Recomputes the identities, stops on a mismatch or a planning file with no row, and writes each obligation's cases |
| design passes, step 4 | Runs `/test-planning` before the failing test on the no-spec route |

A step that needs the plan and finds no `test-plan.md` stops and runs
`/test-planning`. It doesn't read the missing file as nothing to test.
