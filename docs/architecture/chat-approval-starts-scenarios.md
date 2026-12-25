---
status: accepted
diagram: data-flow
supersedes: person-starts-live-scenarios
governs: design-method, agent-host
---

# A yes in chat starts a live scenario run

## Decision

The agent starts a live scenario run after the maintainer says yes to it in chat. Before asking, the agent shows which scenarios will run and how many sessions that takes. This is a rule the agent follows, and the runner doesn't enforce it.

## Boundary

![The agent shows the plan, and starts a run after the maintainer says yes in chat.](drawings/chat-approval-starts-scenarios-data-flow.svg)

A solid arrow is a call or a reply, and a dotted arrow is a path that skips the maintainer's yes. The dashed amber circles are the threats this decision accepts.

## Context

Previously, a run started only when a person typed `y` at a terminal (`person-starts-live-scenarios.md`). The main reason was cost, since #1190's first run reported $9.54. However, the maintainer runs the sessions on a subscription, so a run adds no separate charge. It uses part of the subscription's limit, which other work shares.

The terminal step also meant the maintainer had to leave the chat to start a run they had already agreed to. Without it, the agent can change an instruction, run the scenarios that cover it, and bring back the results.

The test sessions run with auto-approve on, and only a person grants that. The maintainer's yes to the run covers those sessions. Each one works in a throwaway repository with a local remote, a local tracker, and no GitHub token.

## Threat model

### Defends against

Nothing. This record removes the terminal check that `person-starts-live-scenarios.md` described, before it was built. The runner can't read the chat, so it can't tell whether the maintainer said yes.

### Must keep catching

None.

### Accepts

1. (E1) An agent that starts a run without a yes, attended or not: `<runner> all --start`
2. (E2) A session started without the runner: `claude -p "<the scenario's prompt>"`

We accept both because the likely cost is part of the subscription's limit, and we found no case of an agent doing either. Each session the runner starts has a cap and works only in a throwaway repository, and every attempt leaves its folder. E2 is possible today, and Claude Code keeps its transcript. If either becomes a problem, we can add a check then.

## Direct baseline

Keep the `y` typed at a terminal. It stops an agent that starts a run without asking. However, the maintainer has to run every command by hand, including the ones they already approved in chat.

## Owns truth

The maintainer decides whether a run is worth its share of the subscription's limit. The agent shouldn't decide this, since it can't see what other work needs the limit that week. The runner can't decide either, because it counts sessions but can't judge whether the results are worth them.

## Considered

- **A Claude Code prompt before each run.** An `ask` rule would show the maintainer the command first. We didn't choose this because Claude Code has skipped that prompt in auto mode, as `prompt-approves-person-commands.md` describes. Closing that gap takes a worktree guard rule that every wfctl user would install, for a tool only wfctl's maintainer runs.
- **Refuse to start while auto-approve is on.** This would stop an unattended agent from starting a run. We didn't choose this because no agent has done it, and unattended agents can already launch review panels, which use the same limit.
- **Let the agent start any run without asking.** We didn't choose this because repeated runs add up against a limit that other work shares.

## Consequences

1. Running the command without `--start` prints the plan and starts nothing. The plan shows the wfctl commit, the model, the number of sessions, and the cap for each one.
2. A yes covers the run the agent described. A larger run needs another yes.
3. An agent that ignores the rule can use up part of the subscription's limit before anyone notices.

## Log

- 2026-12-24  proposed    — #1245: the maintainer runs sessions on a subscription, so the terminal step costs more than it protects
- 2026-12-24  accepted    — approved at the permission prompt · drawing drawings/chat-approval-starts-scenarios-data-flow.svg sha256:59cfc62167fe
