---
status: proposed
governs: design-method
---

# The issue skill keeps a short core and loads guidance by issue type

## Context

The `writing-an-issue` skill gives an agent one method for every issue it files: duplicate search first, then the shared format, a drawing, checked premises, and acceptance criteria scaled to the work. #1057 asks for guidance per issue type (bug, enhancement, research, epic, and follow-up) and for a small bug not to carry an epic's documentation. It also asks for the core to stay focused and to load type guidance and examples only when they're needed.

Five skills file issues today, and each carries its own instructions for the body. Only `speckit-delivery-plan` has written rules, and the maintainer decided on 2026-12-08 that the new skill owns one shared format, with delivery issues adding their own Entry Points and Estimate sections. The search the skill runs first is settled in `backend-tracker-searches-issues.md`.

## Verified

- `wfctl/agents/skills/speckit-delivery-plan/references/issue-grouping-patterns.md:114-127` lists the "Issue Body Quality Rules": summary sentence, Context, Entry Points, Acceptance Criteria, Verification, Dependencies, References, and Estimate.
- The five filing sites are `wfctl/agents/commands/speckit.analyze.md:272`, `wfctl/agents/skills/speckit-delivery-plan/SKILL.md:107`, `wfctl/agents/skills/end-session/SKILL.md:257`, `wfctl/agents/skills/fanning-out-code-review/SKILL.md:144`, and `wfctl/agents/skills/opening-a-change/SKILL.md:132`. Each calls `wfctl issue create` with a body it writes itself.
- `.agents/skills/NOTICES.md` lists `speckit-analyze` as derived from Spec Kit, and none of the other four. The analyze filing rule is in `wfctl/agents/commands/speckit.analyze.md`, the command file wfctl owns, so all five sites can be edited in place.
- In the #1057 baseline (`scans/1057-evaluation.md`, finding 5), delivery issues had acceptance criteria 10 of 10 times, against 4 of 12 for review follow-ups and 1 of 5 for analyze findings.

## Assumed

- The type an agent picks decides which reference file it reads. If agents misjudge the type often, such as filing research as an enhancement, the per-type split adds a wrong turn that one file wouldn't. The targeted checks in #1057 would show this.
- An agent reads a reference file the core names when that file's condition applies. If it skips them, the type guidance doesn't reach the issue, and the follow-up check in #1057 (replaying #171 and #807) would fail.

## Direct baseline

One `SKILL.md` holds everything: the flow, the six states, the shared format, and the guidance for all five issue types. The five filing sites replace their own body instructions with a pointer to it. This adds no new files beyond the skill itself, and the format still has one owner.

## Decision

The skill has a short core and loads the rest by need:

1. `writing-an-issue/SKILL.md` holds the flow from search to filing, the six states the agent reports, and the rule for asking before filing when the user didn't ask.
2. `references/issue-format.md` holds the shared format: Goal, Context, Visualization, Scope (with Dependencies), Decisions and constraints (with verified and assumed premises), Acceptance criteria (each with how it's verified), and References.
3. `references/<type>.md` holds one file each for bug, enhancement, research, epic, and follow-up. The agent reads only the one that fits.

The five filing sites point at the skill and say whether the user asked for the issue. `speckit-delivery-plan` keeps its grouping rules and points at the shared format, adding Entry Points and Estimate as its own sections.

## Diagram

```
                baseline                                decision

stable    ┌──────────────────────────────┐     ┌────────────────┐   ┌────────────────────┐
          │ SKILL.md: flow, states,      │     │ SKILL.md: flow,│──►│ issue-format.md    │
          │ format, five types           │     │ states (core)  │   │ (new)              │
          └──────────────────────────────┘     └────────────────┘   └────────────────────┘
                 ▲ reads all of it                ▲         │ reads one
═══ skills point at the issue skill (in force after this branch) ═══════════════════════════
                 │                                │         ▼
volatile  ┌──────────────────┐             ┌──────────────┐ ┌──────────────────────┐
          │ five filing sites│             │ five filing  │ │ <type>.md ×5 (new)   │
          └──────────────────┘             │ sites        │ └──────────────────────┘
                                           └──────────────┘
```

The two graphs differ by six files, and by what one filing reads. To file a one-line bug, the baseline loads every type's guidance, and the decision loads the core, the format, and `bug.md`. The change the decision is built to absorb is a new issue type, or a change to one type's guidance. In the baseline that edit lands in the one file every filing reads. In the decision it lands in one type file that only that type reads, and the core and the format don't change. A change to the shared format touches one file in both.

## Considered

- **One `SKILL.md` (the direct baseline).** Equally simple to maintain, and the format still has one owner. We didn't choose it because every filing would load the epic and research guidance, which #1057 asks the skill to avoid, and the review follow-ups that most need the skill are the smallest issues.
- **Each filing site keeps its own guidance.** This needs no new skill, but it leaves five copies of the issue rules that drift apart, which the baseline shows already happened. Only delivery issues reliably had acceptance criteria.
- **A format check in `wfctl issue create`.** It could confirm the headings are present but not whether they say anything, and the baseline found that a longer issue isn't a better one. It would also have to know each repository's own template.

## Consequences

- Adding an issue type is one new reference file and one line in the core.
- The core has to name each reference file and when to read it, or the agent won't load it.
- `speckit-delivery-plan` loses its "Issue Body Quality Rules" list and gains a pointer, so a repository that customized that list has to move its change into its own issue template.

## Verification

- Replay #171 and #807 through the skill as follow-ups, and #365 as a bug, and confirm each draft has a done condition and only the guidance its type needs.
- `tests/test_skill_cross_references.py` covers that every reference file the core names exists.

## Log

- 2026-12-08  proposed  — #1057: level 3 of the issue skill's design, approved in conversation
