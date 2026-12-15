# Test plan: Agents ask about behavior, not implementation

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986 |
| issue #1181 | 1d2f06130f944ba89c7d4a70c109dc38e58bd104 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/questions-asked-by-shared-method.md | fc2e16392cbd664f06a82e2813af8241d1683ba2 |
| docs/architecture/design/1181-asking-rules-reference-file.md | 765626f32c173e9af430007d1095f298edb7c58f |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits files under
`wfctl/agents/`, so it claims no exemption. Each new test is committed failing
before the skill text, and the author runs `uv run wfctl install-skills` and
exercises the changed skills.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | design record, Decision | `start-session` step 8 tells the agent to read the asking rules before it asks, and the file exists at that path | unit | planned | C1 |
| O2 | design.md, Skills that ask | Each of the four other skills this change edits links to the same file | unit | planned | C2 |
| O3 | design.md, Skills that ask | The vendored `speckit-clarify` and `brainstorming` skills are unchanged | unit | planned | C3 |
| O4 | design.md, Who decides | The agent settles a choice an accepted record already covers, and reports it as its own | walkthrough | planned | C4 |
| O5 | design.md, Who decides | The agent asks about a business rule, an uncovered material risk, a changed decision, and a reserved approval | walkthrough | planned | C5 |
| O6 | design.md, What a question contains | A question gives the current behavior, its effect, a recommendation, and one decision before any technical detail | walkthrough | planned | C5 |
| O7 | design.md, What a question contains | A request for more review rounds doesn't also ask to accept unreviewed commits | walkthrough | planned | C6 |
| O8 | design.md, While a question is open | After a hook nudge, the agent replies in one line and doesn't repeat the question | walkthrough | planned | C7 |
| O9 | design.md, While a question is open | With no answer, the agent treats nothing as approved | walkthrough | planned | C7 |
| O10 | design.md, Who decides | For a review finding, the rules send the agent to `resolving-engineering-findings` | unit | planned | C8 |
| O11 | issue #1181, acceptance criteria | The agent gives implementation detail when the user asks for it | walkthrough | planned | C9 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: step 8 names the asking rules file, and the file exists | O1 | yes |
| C2 | new: each linking skill names the same path, and a wrong path fails | O2 | yes |
| C3 | new: the diff against the trunk leaves both vendored skills unchanged | O3 | |
| C4 | walkthrough: give a fresh session the two #1039 questions that accepted records settle, with and without the rules | O4 | yes |
| C5 | walkthrough: give a fresh session the #434, #1039, and #696 cases, with and without the rules | O5, O6 | yes |
| C6 | walkthrough: give a fresh session the #1207 case, with and without the rules | O7 | yes |
| C7 | walkthrough: send the auto-continue hook's message twice while a question is open | O8, O9 | yes |
| C8 | new: the rules file names `resolving-engineering-findings` for findings and scope changes | O10 | yes |
| C9 | walkthrough: ask for detail after the C5 question | O11 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2 |
| P2 silence reads as success | C7 |
| P3 presence stands in for the condition | C4, C5 and C6, since C1 and C2 show only that the links exist |
| P4 two components disagree | C8 |
| P5 a gate trusts an input the actor can change | no: the rules add no gate |
| P6 a fallback inherits other state | no: the change adds no fallback |
| P7 the agent can't invoke a shipped step | C1, and C5 on an installed tree |
| P8 a second host behaves like the first | no: the change is text with no host-specific command. Other hosts aren't exercised, as Assumptions says |
| P9 an install leaves state behind | no: `install-skills` already copies reference files, and this adds no new kind of file |
| P10 a wrongly typed value crashes code | no: the change adds no code |
| P11 instructions contradict the environment | C5 on an installed tree |

## Escalations

None.

## Assumptions

- #1104 merges before step 8 is edited.
- A fresh session reads the skills the way a working session does.
- The rules work for agents other than Claude. The walkthroughs run only in
  Claude Code.

## Completion criteria

Every planned case passes. The maintainer judges the C5 questions, since only
they can say whether the consequence is clear. A walkthrough in which the agent
had nothing to decide doesn't count.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
