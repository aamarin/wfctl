---
status: superseded
diagram: data-flow
governs: design-method, agent-host
---

# A person starts each live scenario run

## Decision

The scenario runner starts agent sessions only after a person types `y` at a terminal. Before it asks, it checks every starting state and prints the wfctl commit, the model, the number of attempts, and the most the run can cost. No flag or setting skips the question.

## Boundary

![A paid run starts only after a person types y at a terminal.](drawings/person-starts-live-scenarios-data-flow.svg)

A solid arrow is a call, and a dotted arrow is a path the runner can't see. The red edge is what the runner refuses. Green circles are caught threats, dashed amber circles are accepted ones, and blue squares are ordinary work that has to pass.

## Context

The runner in #1245 starts real agent sessions, which cost money. #1190's first run cost $9.54. The sessions also run with auto-approve on, which only a person grants. An agent working on wfctl has reasons to start a run, since the testing policy asks the author of an instruction change to exercise it.

## Threat model

### Defends against

An agent that starts a paid run with nobody agreeing to it. It might copy the command from a doc or an issue, or retry it with an answer piped in. The agent isn't trying to hide what it does. Its shell commands have no terminal, so it can't answer the question.

This doesn't stop an agent that sets out to get past the question. This control only decides whether a run starts. What a session can do once it's running is limited separately: it has a dollar cap, a local remote, a local tracker, and no GitHub token.

### Must keep catching

1. (E1) An answer piped in: `echo y | <runner> all`
2. (E2) No terminal to answer from: `<runner> all < /dev/null`
3. (E3) A flag that skips the question: `<runner> all --yes`

### Accepts

4. (E4) A terminal the agent makes: `script -qc "<runner> all"`
5. (E5) A session started without the runner's question: `claude -p "<the scenario's prompt>"`

Both take deliberate steps, and the runner can't tell E4 from a person. The session cap limits what E4 can spend, and each attempt leaves its folder and its cost. E5 is possible today without the runner, and Claude Code keeps its transcript.

### Must let through

6. (L1) Checking the starting states and printing the plan with no terminal: `<runner> all --plan`
7. (L2) Checking saved results again: `<runner> --recheck`
8. (L3) The test suite, which starts no session: `uv run pytest`

## Direct baseline

Print the cost and start at once, as #1190's scripts did. A README said that a person starts them, and nothing checked. An agent that ran the command would have spent the money.

## Owns truth

The person at the terminal owns "is this run worth its cost?" The agent shouldn't answer, since it doesn't pay for the run and would be approving its own work. The runner can't answer either, because it can work out the most a run can cost but not whether the result is worth it.

## Considered

- **Let the agent run it after Claude Code asks the user**, as the four person-only commands do. The user wouldn't need a terminal. We didn't choose this because it adds a permission rule and a worktree guard rule that every wfctl user would install, for a tool only wfctl's maintainer runs.
- **A spending limit with no question.** The agent could run small checks alone. We didn't choose this because the issue says a person starts the runner, and repeated small runs add up.
- **A setting that turns the question off.** We didn't choose this because an agent can change a setting as easily as it can run the command.

## Consequences

1. The maintainer runs the command in their own terminal, and an agent can prepare it and read the saved results.
2. An unattended session can't produce new scenario results.
3. Each form under "Must keep catching" and "Must let through" gets a test.

## Log

- 2026-12-23  proposed    — #1245: the issue says a person starts the runner, since each session costs money and runs with auto-approve on
- 2026-12-23  accepted    — approved at the permission prompt · drawing drawings/person-starts-live-scenarios-data-flow.svg sha256:816f808246e2
- 2026-12-24  superseded  — by chat-approval-starts-scenarios
