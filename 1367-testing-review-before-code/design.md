# Implementation waits for a testing review
Contexts: evidence-and-derivation, design-method

## Problem Statement

Every test plan on the spec route is reviewed by an independent testing reviewer before any code is written, whether or not the plan review has an exception. wfctl holds the implement step until that review names the current plan and leaves no BLOCKER open, and an agent can run the review on its own.

Currently, an exception for the plan review lets implementation start on a test plan nobody reviewed. `wfctl status --json` lists the testing review as `needs-run`, but the next command is still `/speckit.implement`, and that command tells the agent to go on.

## Who it is for, and what success looks like

These answers come from issue #1367 and the maintainer's decisions of 2026-12-22, since the run is under auto-approve and nobody was asked.

1. The change is for a maintainer who runs agents unattended. An agent follows `next_command`, so the stop has to be there.
2. It succeeds when a branch with the exception can't be sent to code without a testing review, and running that one review is enough to go on.

## Behavior

The hold applies when the plan review has an exception and `tasks.md` has an incomplete task. The table lists each state of the test plan.

| Test plan | Reason shown at `implement` | Next command | Automatic |
| --- | --- | --- | --- |
| No `test-plan.md` | no test plan to review | `/test-planning` | yes |
| No `Reviewed` line for the planned part | no testing review recorded, and an exception for the plan review doesn't cover it | `/testing-review` | yes |
| `Reviewed` line names an older planned part | the test plan changed since its testing review | `/testing-review` | yes |
| `testing-review.md` is missing or can't be read | can't read the findings | `/testing-review` | yes |
| `Reviewed` line names the current planned part, and a BLOCKER is open | the testing review left a BLOCKER open, with its ID | `/testing-review` | no, it needs a person |
| `Reviewed` line names the current planned part, and no BLOCKER is open | none | `/speckit.implement` | yes |

Status before and after, with the exception and no review:

```
before                                 after
implement  ◐  0/12 done  ← current     implement  ◐  0/12 done  no testing review
                                                     recorded, and an exception …
next: /speckit.implement               next: /testing-review
```

These cases route as they do today:

1. The plan review has no exception.
2. The plan review has a sign-off, which needs an earlier report.
3. The change has no spec. The design passes run the testing review there.
4. Every task is complete.
5. The host blocked an action, so `report-block` holds the step.

Running `/testing-review` starts a reviewer in a fresh context, which writes `testing-review.md` and the plan's `Assessment`. If a BLOCKER is open, the agent stops before code and asks the person who decides it right away, without refining the plan first. The answer goes through the steps `design-passes` already has, and the reviewer closes the BLOCKER. If no reviewer can start, the agent asks for a new session, as it does today (#1065 covers that case).

The rule decides only whether implementation may start. It doesn't say how a finding is answered, deferred, or closed.

## Recommended Direction

The `implement` reader calls the readiness check that already compares the plan with its review. If the check isn't `current`, the reader holds the step and names the command that clears it. If it is, the reader looks for an open BLOCKER in `testing-review.md`, using the parser that already reads that report, and holds the step for a person when it finds one. The status payload, `next-step.md`, and the auto-continue hook all take the next command from there, so none of them needs its own rule.

`/testing-review` is a command file that points to the skill's existing pre-code mode. The skill has no command today, so an agent couldn't run it by name.

`speckit.implement.md` stops in states 1 and 2 with or without the exception. It names `/testing-review` when the exception exists, and `/plan-review` otherwise. With the exception, it also stops on an open BLOCKER.

## Boundaries and Ownership

1. wfctl decides whether implementation may start. The agent shouldn't, because it would be deciding whether its own plan needs a review.
2. The testing reviewer writes the `Reviewed` line. wfctl only compares it with the plan, and reads the findings, so it can't tell whether the review was any good or which session ran it.
3. The person a BLOCKER names, or the maintainer, settles it, and the testing reviewer closes it. wfctl never does.
4. The maintainer decides whether the testing review can be waived. wfctl offers no waiver.

The amendment to `docs/architecture/pre-code-testing-review.md` holds the first point. The maintainer accepts it, since the record is on `main`.

## Software design decisions

- docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md — the `implement` reader holds the step and names the command that clears it.

## Checked and assumed

Checked in the code on 2026-12-28:

1. `speckit.implement.md` states 1 and 2 still go on with the exception after PR #1375 merged.
2. An exception wins before the plan review pass's reader runs, so that reader can't hold the step.
3. A step with a reason routes to its own command with `auto` false, so naming another command needs a new field.
4. `_testing_review_check` reads `needs-run` when `test-plan.md` is missing.

## Key Assumptions to Validate

- [ ] An agent under auto-approve runs `/testing-review` when `next_command` names it. The walkthrough shows this.
- [ ] No reader of the status payload expects the current step's reason to come with `auto` false. Search the readers and their tests in the plan step.
- [ ] A command file named `testing-review` installs beside the skill with no name conflict. `install-skills` and the cross-reference tests show this.

## MVP Scope

1. The hold, with its reason and next command.
2. The `/testing-review` command file, and a spec route entry in the skill's `Who runs it` section.
3. The `Assessment` check in `speckit.implement.md`.
4. The readiness reason, which currently names `/plan-review`.
5. The record amendment, the tests, and the release note.

## Not Doing (and Why)

- A waiver for the testing review — the maintainer ruled it out without their explicit approval.
- The case where no reviewer can start — #1065 covers it.
- New steps for answering, deferring, or closing a finding — the existing workflows cover them, and an earlier version of this design that added its own caused repeated review findings.
- A fix for the conflicting instructions on a deferred BLOCKER in `design-passes` and `test-planning` — they're already on `main`, and they need their own issue.
- The sentence in `speckit.tasks.md` that names `/plan-review` for an answered outcome — a row in the plan contract says the same, and another branch owns that file.
- A hold after every task is complete — it would reopen finished work from before this check.
- Edits to `opening-a-change`, or to `test-planning` beyond the implement row of its plan contract — other branches are changing them, and the maintainer allowed that one row.

## Variations set aside

- A pass under `plan`: refining the plan later would send the whole pipeline back.
- A command that exits 1 at the start of implement: it works only if the agent runs it.
- `/plan-review` running only its testing half: the person has just said that command doesn't apply.
- Refusing the exception until the testing review exists: the order would be harder to follow, and a plan refined later would still get through.

## Open Questions

None.
