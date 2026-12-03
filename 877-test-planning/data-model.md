# Data model: Test planning before implementation

A test plan is one markdown file per change. wfctl's code doesn't read it, so
the entities below describe what an agent writes and reads, not a schema wfctl
enforces. `contracts/test-plan-contract.md` gives the exact sections and
columns.

## Test plan

One `test-plan.md` in the folder `wfctl feature-paths` names. A sub-feature
branch resolves to its parent's folder, so it refines the parent's plan.

| Field | Written by | Rule |
| --- | --- | --- |
| Route | planning agent | `spec` or `no-spec`, from whether `wfctl spec none` recorded a no |
| Depth | planning agent | `exemption claim`, `light`, or `full`, by FR-002's rule |
| Sections | planning agent, except `Assessment` | All ten FR-003 names, in order |
| `Assessment` | assessor | Plan review on the spec route. Pending on the no-spec route |

**States**: The plan is either missing, current, or stale.

1. Missing: no file. A step that needs the plan stops and runs `test-planning`.
2. Current: every input's recomputed id matches its row.
3. Stale: at least one id differs. The step sends the agent to
   `test-planning`. Analyze reports it as HIGH, and implement stops.

`test-planning` moves the plan from missing or stale to current.

## Input

One row per file or issue the plan was derived from.

| Field | Rule |
| --- | --- |
| Input | A path relative to the repository or spec folder, or `issue #<n>` |
| Identity | `cat <path> \| git hash-object --stdin`, or `wfctl issue content <n> \| git hash-object --stdin` |

The planning agent computes the identity. Every step that refines or reads the
plan recomputes it before using the plan.

## Obligation

One behavior the change must show.

| Field | Rule |
| --- | --- |
| ID | `O1`, `O2`, and so on. Never reused, and never renumbered on a rerun |
| Source | The requirement, record, policy rule, or issue it comes from |
| Expected outcome | What a test observes. Stated by a source, never by the agent |
| Level | `unit`, `integration`, `end-to-end`, or `walkthrough` for a skill a person exercises |
| Disposition | `planned`, `reused`, `exemption claimed`, `escalated`, `accepted risk (<person>, <where>)`, or `withdrawn (<reason>)` |
| Cases | The case IDs that show it, or the reason it has none |

**Who decides**: The planning agent chooses the level and which tests to
reuse. The sources decide the expected outcome. Only a person gives
`accepted risk`, since the agent would be approving a gap in its own plan.

## Case

One test, new or existing.

| Field | Rule |
| --- | --- |
| ID | `C1`, `C2`, and so on, with the same stability rule as obligations |
| Test | `new: <what it does>` or an existing test as `path::name` |
| Shows | Every obligation ID it shows. A case that shows two obligations is listed once |
| Fails before the change | `yes` for a regression case, otherwise blank |

## Failure family

One row for each of P1 to P11 and each family the testing policy adds.

| Field | Rule |
| --- | --- |
| Family | `P1` to `P11`, or the policy's name for it |
| Applies | The case ID that guards against it, or `no` with the reason |

## Escalation

An expected behavior no source states.

| Field | Rule |
| --- | --- |
| ID | `E1`, `E2`, and so on |
| Gap | What the sources leave unsaid |
| Decides | The person or role who decides, usually the maintainer |
| Held | What the plan does until then, such as "decompose stops" |

## Relationships

```
test-plan ─┬─ Inputs (1..n) ─── identity
           ├─ Obligations (0..n) ◄──shows── Cases (0..n)    many-to-many
           ├─ Failure families (11+) ──guarded by──► Case or reason
           ├─ Escalations (0..n)
           └─ Assessment ◄── written by the assessor only

tasks.md test task ──carries──► Obligation IDs
delivery.md sub-feature ──delivers──► Obligation IDs (each exactly once)
```
