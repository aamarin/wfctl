---
status: accepted
diagram: data-flow
governs: design-method, agent-host
supersedes: developer-approves-saved-guidance
---

# The developer confirms everything in their coding profile

## Decision

Nothing found in a developer's Git history enters their coding profile until the developer confirms its exact text. #1371's rules decide which decisions count as evidence, the agent proposes, and only the developer confirms. The skill does this with instructions and read-only Git commands, and no program enforces it.

The profile is a private `SKILL.md` that coding agents follow. It captures the developer's engineering judgment: how they name things and model a domain, how they break down a problem, how much complexity they accept, when an abstraction is worth it, and how they weigh trade-offs. The goal is code the developer can understand, debug, maintain, and extend without depending on AI. Formatting alone doesn't meet that goal.

The profile holds two kinds of guidance, and each entry says which one it is:

| Kind | What it rests on |
| --- | --- |
| Confirmed preference | Enough independent decisions in the history, and the developer's yes |
| The developer's own statement | The developer's yes alone. It's either a description of how they think, or a preference the history didn't show often enough. The profile says that the history didn't show it |

Everything else stays in a separate evidence file: guesses about reasons, mixed patterns, and candidates the developer rejected, deferred, or said no longer apply. If nothing is confirmed, there's no profile.

A confirmed entry can stop being valid. If a decision behind it turns out not to be the developer's, the entry comes out until the rest of its evidence is checked again and the developer confirms it again.

## Boundary

![Nothing enters the profile until the developer confirms its exact text.](drawings/developer-confirms-profile-guidance-data-flow.svg)

The red line is what the agent should never do. The dotted arrow is a later coding session that loads the profile.

## Context

History shows what happened. It rarely shows why, or whether the developer would choose it again. A formatter, a framework, a colleague, or an agent can each be the real cause of a pattern. A coding agent follows the profile as instructions, so a wrong rule would repeat in all the work it guides.

In the research for #1438, an agent with a bare request wrote four unconfirmed preferences into a skill. With written instructions, no run did that, and every quote the agent kept was in the change it cited (`scans/1438-evaluation.md`).

The record this one replaces, `developer-approves-saved-guidance`, had the same main rule. It depended on an `analyze` command that checked the evidence, asked for `save` in a terminal, and deleted the run. On 2026-12-29, the maintainer changed #1438 to a skill that reads authorized repositories directly, and deferred that machinery to #1461.

**This record adds no security control.** An agent that ignores the instructions could save something unconfirmed, record an answer wrongly, or open a file outside the named repositories. Nobody has accepted those risks for real history, or the open security findings on #1461. Replacing the earlier records doesn't accept them either. #1305 needs its own approval, which covers the remaining risks, before anyone reads real history.

## Direct baseline

Let the agent write the profile from what it finds, and let the developer edit the file afterward. This needs no questions during the scan. However, a wrong rule would already be in use, and the developer would have to notice it.

## Owns truth

The developer decides whether a pattern is a preference they want followed, whether it still applies, and how they think. The agent can't know any of these from the history, because it records the change and rarely the reason.

#1371's rules decide whether a decision counts. The skill links to them and keeps no copy, since a second copy could fall behind.

## Considered

- **Keep the `analyze` command and its checks.** They'd enforce the rule instead of asking for it. We didn't choose this because no run with good instructions has failed in a way they'd prevent. If one does, the maintainer decides whether a small check is worth adding.
- **Save strong patterns without asking.** We didn't choose this because repetition isn't preference. A framework or a project guide can produce the same pattern.
- **Leave out anything the history doesn't show often enough.** We didn't choose this because the developer's own yes is worth keeping. #1371's rules save it as a statement, so nobody mistakes it for something the history showed.
- **Put guesses in the profile with a label.** We didn't choose this because a coding agent could follow one as an instruction.

## Consequences

1. The developer has to answer questions during the scan, about who made each decision and about each candidate.
2. A scan can end with no profile, and that's a normal result.
3. Three planned runs on made-up history show whether an agent follows these instructions. A failure there is the evidence for adding code.
4. Nobody has measured whether a profile makes code easier to maintain. A later evaluation under #1302 tests that.

## Log

- 2026-12-29  proposed    — #1438: the skill now reads Git directly with instructions only, so the earlier record's commands and deletion no longer apply
- 2026-12-29  accepted    — approved at the permission prompt · drawing drawings/developer-confirms-profile-guidance-data-flow.svg sha256:ba2c2ff45175
