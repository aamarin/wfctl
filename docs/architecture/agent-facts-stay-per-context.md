---
status: accepted
diagram: component
governs: install-and-drift, session-continuity, worktree-guard, evidence-and-derivation, agent-host
---

# Each part of wfctl keeps its own table of agent facts

## Decision

Each context that behaves differently by agent keeps its own table, keyed by agent name. Every agent in the install's agent list has an entry in every one of those tables, and each entry says one of four things: what the agent uses, that the agent needs nothing here, that the agent can't support this and wfctl falls back, or that nobody has measured it yet. A test fails when an agent is missing from any table.

The four values are:

1. Uses: the value the context acts on, such as `.claude/settings.json` as the settings file or `CLAUDE_CODE_SESSION_ID` as the session variable.
2. Not needed: the agent works without anything here. For example, Copilot reads `SKILL.md` as written, so it needs no frontmatter change.
3. Unsupported: the agent can't do what this context needs, and wfctl falls back. For example, Bob Shell can't ask the user before a command, so the worktree guard refuses the three person-only commands there.
4. Unknown: nobody has measured whether the agent supports this. wfctl falls back the same way it does for unsupported, and the entry names the issue that will measure it. For example, the session ID variable for Codex is unknown until #159 measures it. Codex 0.171.0 sets `CODEX_THREAD_ID` in every shell it starts, but nobody has checked whether that variable holds the ID of the conversation.

Unknown isn't a catch-all for an entry someone didn't want to think about. An unknown entry without an issue number fails the same test as a missing entry, and moving an entry from unknown to uses, not needed, or unsupported requires a measurement on a named version of the agent.

## Boundary

![Each context keeps its own agent table, and a missing entry fails the test](drawings/agent-facts-stay-per-context-component.svg)

The install's agent list is the set of names `install-skills --agent` accepts, other than `none`. Each table below it belongs to the context that reads it. Install and drift records where each agent's files go, session continuity records which variable holds the session ID, the worktree guard records whether the host can ask the user before a command, and evidence and derivation records which variables show that a shell is running under that agent. The completeness test reads every table and the agent list, and fails when a table has no entry for an agent. The red edge is the claim the test rejects: that a missing entry means the agent needs nothing.

## Context

wfctl supports four agents (Claude Code, Bob Shell, Copilot, and Codex), and they differ in where they read files, which settings they honor, and which safety checks they can run. Currently, that knowledge is spread across about 22 places in 8 files, 18 of them in `cli.py`. They include eight tables, such as `_AGENT_TARGETS` and `AGENT_SESSION_VARIABLES`, and ten `if agent == ...` branches, such as `_merge_hooks`, `_managed_permissions`, and `_protection_gaps`. Nothing lists them, so adding an agent means searching the code for every place that names one.

The bigger problem is that a missing entry means two different things. Copilot gets no frontmatter change because it needs none. Codex and Copilot get no worktree guard hook, because `_merge_hooks` installs it only for Claude Code and Bob Shell, and the code doesn't record that this is a gap. Both look the same in the code: the agent isn't mentioned.

This means a user who runs Codex or Copilot as their main agent works without the guard, and nothing tells them. Without the guard, nothing stops an agent from writing to another worktree or writing a review note by hand. CI trusts every review note it finds, so a note written that way could pass a PR nobody reviewed. The maintainer doesn't run either agent as the main one, but wfctl is installed in other people's repos, and their users could.

Correcting a fact costs the same search. #554 found that Bob Shell never read the approval rules wfctl merged into `.bob/settings.json`, and the fix had to find every place that assumed it did.

This question was the subject of the acceptance trial for the `architecture-design` skill (#150), run on #159. The drivers were ranked in this order:

1. wfctl never treats an agent that can't run a safety check as if it were covered. This is the property the decision preserves.
2. Adding an agent, or correcting a fact about one, shows every place that needs a change.

A third input is a constraint rather than a driver. Agent facts stay in wfctl's code and never in a repo's committed config (`no-hardcoded-agent.md`, `session-identity-from-named-agent.md`).

## Direct baseline

The baseline keeps every table and branch where it is and adds one test that lists the known customization points and checks each agent is mentioned at each one.

That test would find a new agent nobody added to `_AGENT_TARGETS`, but it can't separate "needs nothing" from "can't do this". An `if agent == "claude"` branch with no `else` gives Codex the same empty result whether Codex needs nothing or is left unprotected. As a result, the baseline meets driver 2 and fails driver 1.

## Owns truth

Install and drift decides which agents wfctl knows, since installing an agent's files is what makes that agent exist for a repository. Another context shouldn't add an agent on its own, because an agent with a session variable and no install target can never be installed, and no test would catch the mismatch.

Each context records what each agent needs from it and whether the agent can support it. Four contexts keep a table:

1. Install and drift records where files go and which settings file gets merged.
2. Session continuity records which variable holds the session ID.
3. The worktree guard records whether the host can ask the user before a command.
4. Evidence and derivation records which variables show that a shell is running under that agent.

A central module could hold these values, but it can't decide what "unsupported" means for a context. Only the code that falls back knows what falling back does, and that code changes with its context.

The agent host decides what it reads and honors, and wfctl can't compute that. Each entry is a measured fact about a version of the host, the way `session-identity-from-named-agent.md` measured `CLAUDE_CODE_SESSION_ID`, and #554 showed what happens when one is assumed.

## Considered

- One profile per agent in a central module, holding every customization point, with the same four values. This is equally sound on driver 1, and it beats the decision on driver 2, since a new agent is one file. We didn't choose it because every context would import that module, making it a new shared package, which is a Context Map change. It would also move each fact away from the code that acts on it. The completeness test gives the same list of places to fill, so the central module's advantage is smaller than it looks. If the tables start sharing most of their fields, or more than about five contexts grow one, the central profile becomes cheaper and this decision should be revisited.
- One class per agent behind a factory, as #159 lists. We didn't choose it because two of the four agents can't honor a shared `install()`. Codex has no repo-local prompt folder, and Bob Shell reads Claude Code's `disable-model-invocation` key literally, so a command's body never runs (#84). An interface that half its implementations can't honor hides the "unsupported" case instead of recording it.
- The tracker backend's shape, a data file per backend that maps each verb to a command. We didn't choose it because the direction is reversed. wfctl calls a tracker's commands, while an agent host reads files wfctl writes and calls wfctl's hooks. The tracker's `unsupported` answer for a verb a backend lacks is the same idea as the unsupported value here, and this decision reuses it.

Making these tables a stable interface was also considered and not adopted. They are internal to wfctl, so renaming one updates every caller in the same change. What they need is to be easy to read and checked by a test, and that is what the completeness test adds.

## Consequences

The ten `if agent == ...` branches become lookups in their context's table, and each table gains an entry for every agent. That includes the gap this record names: Codex and Copilot get an explicit "unknown" entry for the worktree guard hook, naming #375, until someone measures whether either can run a hook before each shell command.

Adding an agent is a code change in each table, not a single data file. The failing test lists every table that needs an entry. Whether a new agent should be a data-only change is still an open question for #159.

Reporting what an agent can't support to the user, such as during `install-skills`, is behavior and needs its own level-1 decision. #375 tracks what each agent needs before a functional skill can run.

A test can't find a table nobody registered with it. A second check fails on an agent name compared as a string literal outside a registered table, such as `agent == "bob"`, so a new branch shows up in CI instead of joining the 22 places above.

## Log

- 2026-12-08  proposed    — #150 acceptance trial on #159; the `architecture-design` skill's proposal for who keeps agent-specific knowledge
- 2026-12-08  accepted    — approved at the permission prompt · drawing drawings/agent-facts-stay-per-context-component.svg sha256:f22e3af958fc
- 2026-12-08  amended     — after the code review: the Codex example names #159 and says what Codex 0.171.0 sets, the agent list leaves out `none`, the Boundary and drawing add evidence and derivation's table, and the Context count no longer reads as 8 + 10 = 22
- 2026-12-08  accepted    — approved at the permission prompt · drawing drawings/agent-facts-stay-per-context-component.svg sha256:1439c04ca25e
- 2026-12-08  amended     — after code review round 3: Owns truth lists all four contexts' tables, and the drawing's red edge starts at the agent list instead of inside evidence and derivation
- 2026-12-08  accepted    — approved at the permission prompt · drawing drawings/agent-facts-stay-per-context-component.svg sha256:a123c9ccf15a
