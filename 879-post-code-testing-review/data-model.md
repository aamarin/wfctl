# Data model: Post-code testing review

The feature adds no stored state to wfctl. The entities below are what the
testing reviewer reads and writes, as files an agent handles.

## Inputs the reviewer reads

| Input | Where | What the reviewer takes from it |
| --- | --- | --- |
| Run record | `<reports folder>/run.json`, written by `wfctl review start` | The run's head and the commits it covers |
| Test plan | `test-plan.md` in the folder `wfctl feature-paths` names | `Inputs`, `Policy`, `Obligations`, `Cases`, `Failure families`, `Escalations`, `Assessment`, and `Implementation` |
| Testing policy | Accepted records whose name starts with `testing-policy`, from `wfctl arch context` | Which exemptions exist, their conditions, and any coverage rule |
| Commits | `git show <sha>` for each commit in the run | The tests and code the change adds, and the order they were committed in |
| Verification result | The `definition of done` fact in `wfctl status --json` | A full pass, a light pass, no verification declared, or none recorded at HEAD (research R2) |

## Testing report

One file per reviewer per run, `<reports folder>/<id>.md`, such as `t2.md`.

| Part | Content | Rule |
| --- | --- | --- |
| Title | `## Testing review: <branch>` | |
| `Reviewed` line | The run's head, at least seven hex digits | `wfctl review check` counts the report only when it names the head |
| `Plan` line | The plan's identity (research R3) | Present even when the plan is missing, reading `none: no test-plan.md` |
| `Policy` line | Paths of the testing policy records applied | `none` when no policy applies |
| Obligation table | One row per obligation in the plan | See below |
| Dimension sections | `### Requirements and risk coverage`, `### Plan fulfillment`, `### Structural coverage`, `### Defect detection` | Each states what it checked, also when it found nothing |
| Findings | `SEVERITY location — defect → fix`, most severe first | An unresolved obligation's finding is a `BLOCKER` |
| Verdict | `Verdict: Approve` or `Verdict: Request changes (<reason>)`, last line | `Request changes` while an obligation is unresolved or a `BLOCKER` or `WARNING` stands |

### Obligation row

| Field | Content |
| --- | --- |
| Obligation | The plan's id, such as `O3` |
| Status | `verified`, `exempted`, `accepted risk`, or `unresolved`. A withdrawn obligation's row carries the marker `withdrawn` here instead, which isn't a fifth status |
| Evidence | The case, test, and commits the status rests on, with `not replayed` on every failing-commit claim, or the policy rule or acceptance it relies on, with `location not checked` where the reviewer couldn't read the place |
| Finding | The finding's number, or blank |

The number of rows equals the number of obligations in the plan.

### How a plan disposition maps to a status

The plan's disposition says what the planning agent intended. The status says
what the reviewer found at the head.

| Plan disposition | Status when the evidence holds | Status otherwise |
| --- | --- | --- |
| `planned`, `reused` | `verified`: the named test exists at the head, its `passes at` row names the head or a commit the run's later commits don't change it from, its assertion shows the expected outcome, and a case marked `Fails before` has a not-replayed failure claim that holds by FR-005 in one of its three forms, including a case that came after its code, whose commit holds the code and whose test is at the head | `unresolved` |
| `exemption claimed` | `exempted`: an accepted policy grants the exemption and the change meets its conditions | `unresolved` |
| `accepted risk (<person>, <where>)` | `accepted risk`: the row names a person, not an agent, and a place. Where the reviewer can read the place, it holds the acceptance (research R8) | `unresolved` |
| `escalated` | none: an escalation waits on a person | `unresolved`, with Evidence naming the `Escalations` entry. The coordinator gives its finding `escalated` again on every later run, with no new `/test-planning` run or fix commit (FR-013) |
| `withdrawn (<reason>)` | the `withdrawn` marker: the reason holds, such as an obligation merged into another one still in the plan. This check is FR-004's | `unresolved`, with a finding saying why the withdrawal doesn't hold |

### State of a report over a run

```text
written ──► counted (names the head, verdict last)
   │
   └──► not counted (names another commit, no verdict, cut off)
```

Once counted, a report stays counted for its run. A later commit starts a new
run, so a counted report covers only the commits its run listed.

## Plan disposition after reconciliation

The agent running the panel resolves each unresolved obligation one way:

| Outcome | What changes | Who acts |
| --- | --- | --- |
| Fixed | A commit adds or strengthens the test, and the plan's `Implementation` row is updated. The next run reviews the commit | Implementing agent |
| Escalated | The panel's table gives the finding the disposition `escalated`. The coordinator runs `/test-planning` with the finding, which sets the obligation's disposition to `escalated` and adds an `Escalations` entry, and changes nothing else. The PR body's testing section names it (research R11) | The planning skill records it, a person decides it |
| Rejected | Nothing changes. The disposition table names the test and commits that verify the obligation, or the policy rule that exempts it | Implementing agent, with evidence |
| Accepted risk | The disposition becomes `accepted risk (<person>, <where>)` | Only a person |
