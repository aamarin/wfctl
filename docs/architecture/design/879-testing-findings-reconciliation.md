---
status: proposed
governs: design-method
---

# The panel skill sends testing findings to the testing review's rules

## Context

The agent that runs a review panel is usually the agent that wrote the change.
It reads `fanning-out-code-review` and gives every finding one of three
dispositions: applied, accepted, or rejected, each with a reason. For a code
finding, a wrong rejection costs a defect that the maintainer may still catch
at the PR.

A testing finding costs more when it's rejected wrongly. An obligation the
panel leaves unresolved, with no fix and no person asked, is the invisible
exemption #623 rules out. The level-2 decision limits what the agent can do
with one (`post-code-testing-review-group.md`). It can reject a testing finding
only by showing the obligation is verified or exempted, and it resolves the
rest with a fix commit or an escalation to a person. Those rules have to reach
the agent at Step 5 of the panel skill, which is where it writes dispositions.

The testing reviewer reads `testing-review`, and the coordinator reads
`fanning-out-code-review`. Neither reads the other's skill unless something
sends it there.

## Verified

- `fanning-out-code-review/SKILL.md` Step 5 defines the three dispositions and
  the table, and Step 2 tells each reviewer to read its group's skill by path.
  Nothing in it reads a group's skill for the coordinator's own use.
- `fanning-out-code-review` is wfctl's own skill. `NOTICES.md` names no
  upstream for it, so an edit there survives an upstream pull.
- `receiving-code-review` is derived from obra/superpowers (`NOTICES.md`), so
  an edit there is reverted by the next upstream pull
  (`vendor-upstream-skills.md`).
- `wfctl review groups` prints each group's skill in its second column, so the
  coordinator knows which skill a group runs.

## Assumed

- `testing-review` is the only group skill whose findings need dispositions of
  their own. If a second one appears, such as a group for accessibility rules,
  the paragraph below becomes a general rule that reads any group skill's
  reconciliation section.

## Direct baseline

`fanning-out-code-review` stays unchanged. The `testing-review` skill states
the disposition rules in its post-code section, which only the testing
reviewer reads.

## Decision

`fanning-out-code-review` Step 5 gains one paragraph for a group whose skill
is `testing-review`. It sends the coordinator to that skill's section on
reconciling post-code findings. It also names `escalated` as a fourth
disposition, used only for testing findings, so the disposition table has a
word for the one outcome the other three don't cover. The rules themselves
live in `testing-review`, next to the statuses they refer to, so a change to
the statuses and the rules happens in one file.

Naming the fourth disposition in Step 5 doesn't split the rules across two
files. Step 5 already owns the table's vocabulary, and `escalated` is a word
in that table. When to use it, and what evidence a rejection needs, refer to
the four statuses and stay in `testing-review`.

## Diagram

```mermaid
flowchart TB
  subgraph baseline
    direction TB
    B_coord["coordinator"] -->|reads| B_fan["fanning-out-code-review"]
    B_rev["testing reviewer"] -->|reads| B_test["testing-review: statuses and rules"]
  end
  subgraph decision
    direction TB
    D_coord["coordinator"] -->|reads| D_fan["fanning-out-code-review"]
    D_fan -->|"points to (new)"| D_test["testing-review: statuses and rules"]
    D_rev["testing reviewer"] -->|reads| D_test
  end
```

The two graphs differ by one arrow, from the panel skill to the testing skill.
The change it absorbs is an edit to the statuses or the rules. In both graphs
that edit touches one file. In the baseline, the coordinator never reads the
rules, so the edit doesn't reach the agent that applies them.

## Considered

- The baseline, with the rules only in `testing-review`. We didn't choose it
  because the coordinator never reads them, so it would reject a testing
  finding the same way it rejects a code finding.
- The rules written into `fanning-out-code-review` Step 5. It works, and the
  coordinator reads them in place. We didn't choose it because the rules refer
  to the four statuses, which `testing-review` defines, so the statuses and the
  rules would live in two files and could drift apart.
- The rules written into `receiving-code-review`. We didn't choose it because
  that skill is derived from an upstream, and the next upstream pull reverts
  the edit.
- A general rule that the coordinator reads every group skill's
  reconciliation section. We didn't choose it because only one group skill has
  one, and the paragraph can be widened when a second appears.

## Consequences

The coordinator reads one extra section when a testing group runs. A rename of
that section in `testing-review` breaks the pointer, so a test checks that the
heading the panel skill names exists in the testing skill.

## Verification

- A test checks that `fanning-out-code-review` names a section heading that
  exists in `testing-review/SKILL.md`.
- The walkthrough in `879-testing-report-shape.md` includes the coordinator's
  disposition table, and checks that an unresolved obligation is either fixed
  by a commit or sent to a person, never rejected without evidence.

## Log

- 2026-12-06  proposed  — #879 decides how the coordinator learns the testing findings' disposition rules
- 2026-12-06  revised   — the plan review found the table had no word for an escalation, so Step 5 names `escalated`
