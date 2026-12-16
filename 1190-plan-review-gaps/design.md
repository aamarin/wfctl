# Plan review: close the gaps #1195 left

Contexts: evidence-and-derivation, design-method

## Problem Statement

Plan review stops a third fix to the same rule until the agent has reassessed, asks the maintainer each question once, and keeps private security details out of pushed plan files, even after a finding reopens or a session restarts.

This is for a maintainer who leaves an agent running unattended and reads the result at the PR. The basis is #1190, its acceptance criteria, and the maintainer's decisions on 2026-12-15.

## Recommended Direction

Each gap is fixed where its rule already lives. There is no new skill, pipeline step, review round, or stored file. wfctl answers two questions the agent answers by hand today, and the other changes are to the text of `/plan-review`, `/speckit.tasks`, the test plan contract, the testing rubric, and the report format.

### What the agent sees before a fix (gap 10)

`wfctl corrections --plan PR-003` prints one of these:

```
PR-003: 1 earlier correction of this rule
  round 001  PR-001  applied

PR-003: 2 earlier corrections of this rule — reassess before another fix
  round 001  PR-001  applied
  round 002  PR-002  applied

✗ PR-003: the count is unknown, at least 1
  the review at 2026-12-15T04:19Z has no saved round
  recover the round, or ask the maintainer
```

A known count exits 0, and an unknown one exits 1. The counting rule is in the accepted record `plan-corrections-from-round-records`. If the current report has no saved round yet, the command says to record it first.

### What changes for each gap

| Gap | Change |
| --- | --- |
| 1 | A finding in the report can carry `- Waits on: <decision-maker>`, written when it's about a decision reserved for a named decision-maker. The stop row reads that line instead of inferring it from the evidence. A finding without the line doesn't wait on anyone. |
| 2 | `/plan-review` also grants `wfctl report-block issue-comment` and `wfctl report-block issue-edit`. |
| 3, 4, 9, 11 | One security rule with pointers to it, as the design record below decides. |
| 5 | `/speckit.tasks` records the maintainer's answer under the item in `plan.md` and as the test plan's `answered:` line. If an escalation has no item, only the `answered:` line is written. |
| 8 | The four wording fixes, and the test that asserts the old wording. |
| 10 | The agent runs the command above before each fix, and records each fix before it counts for the next related finding. |
| 12 | A revise run can edit the `## Reassessment` section of `plan.md` for a finding that cites only `test-plan.md`. It does so before `/test-planning` runs, so the test plan records the edited `plan.md`. |

### The test-plan-only edit (scenario 3)

After a fix to `test-plan.md` alone, wfctl still shows plan review as `done` and gives `/speckit.tasks` next. This was reproduced at 406ccb22. No live run has shown whether tasks get written from there. #912 owns the fix, and #502 owns evidence freshness in general. This branch records the result, links #912, and checks the installed workflow once that fix ships.

## Boundaries and Ownership

1. **The correction count.** wfctl computes it from the saved rounds. The agent shouldn't, since it would be counting its own fixes.
2. **Whether two findings are the same kind of defect.** The reviewer decides, since it takes reading the plan, and the agent that wrote the fix shouldn't judge it.
3. **Whether security details can go in the plan files.** wfctl reads the setting from the trunk, since the agent can edit the branch's copy.
4. **Which finding waits on the maintainer.** The reviewer marks it in the report, since it's the one reading the open item when it grades the finding.

Level 2 is answered by the accepted record `docs/architecture/plan-corrections-from-round-records.md`, which governs both contexts.

## Software design decisions

- docs/architecture/design/1190-plan-files-security-exception.md — one security rule for the plan files, with wfctl reading the setting

## Existing code

Checked:

- `wfctl/_review.py`, `trunk_security_findings`, already makes the two checks gap 11 asks for.
- On PR #1225 at 60275299, each round record holds every finding's ID, status, and disposition, and the time it was first recorded.
- A prototype of the counting rule passed 13 cases. On #1182's own plan, it found two of three reviews with no saved round.

Assumed:

- #1182 merges without changing the fields above.
- The agent writes each `## Review` section before it records that round, as `/plan-review` tells it to. If it doesn't, the count reads unknown, which is the safe direction.

## Key Assumptions to Validate

- [ ] The reviewer links repeats reliably. Check with a live run where a fixed finding reopens.
- [ ] The saved records tell a correction from a finding carried forward. Check with tests on real round files once #1182 merges, including findings that aren't related.
- [ ] An unattended agent stops on an unknown count. Check with a live run that has a round file removed.

## MVP Scope

In: gaps 1 to 5 and 8 to 12, the scenario results, and a rerun of any scenario whose text changes.

Order: design, spec, plan, and tests are planned now. Edits to `/plan-review`, the report format, and `testing-review` wait for #1182 to merge. #1183 edits the same command after this branch.

## Not Doing (and Why)

- A running count in the report: it's a counter someone maintains by hand, and one wrong copy carries forward.
- Counting corrections by the agent's own rule names: a new name would restart the count.
- A `wfctl status` hold on the count: the pipeline's gates are #100's.
- The freshness fix: #912 owns it.
- Review-round counting: #1224 counts rounds to allow another review, which is a separate question.
- Gap 13, details in the review reports: it waits on #1175.
- MINOR findings: #1184 covers them.

## Open Questions

- Whether the PR body lists plan review dispositions once #1182 merges. The maintainer decides. Until then, the text stays as it is.
