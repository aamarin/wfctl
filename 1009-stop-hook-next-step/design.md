# A Stop hook keeps an autonomous run moving

Contexts: evidence-and-derivation, session-continuity, attention, install-and-drift

## Problem Statement

When auto-approve is on, an agent works through the pipeline from one step to the next without stopping, and it stops only for a reason on the list in `autonomous-run-stop-condition.md`. A user who leaves a run unattended comes back to finished work or to a stop that names what they need to do.

Currently, the agent often stops between steps when nothing needs a person. A step such as clarify finishes and prints `EXECUTE_COMMAND: speckit.plan`, but nothing in wfctl runs that line. The agent has to act on it, and when it doesn't, the run sits idle until the user asks whether it paused (#1009).

## Recommended Direction

wfctl adds a managed Stop hook, `wfctl hook auto-continue`, to the `claude` layer. When the agent tries to end its turn, the hook reads `wfctl status --json`. If no reason on the stop list holds, the hook blocks the stop and sends the agent back with the next command.

The hook lets the stop through in these 7 cases:

1. Auto-approve is off.
2. The story is complete, so `next_command` is null.
3. The `attention` field names a reason a person is needed.
4. The user started the turn with a message that isn't a pipeline command, such as a question.
5. The context has reached the session restart threshold, so the restart hook takes over.
6. Subagents the agent launched are still running, and their results start the next turn.
7. The hook has already sent the agent back 3 times in a row with no change in the pipeline.

The orchestrate skill changes too, so a finished step starts the next command in the same turn instead of printing it. The skill change alone was the direct baseline. We didn't choose it on its own because it depends on the agent following an instruction, and that is what failed in #1009. With both, the hook fires less often, and it catches the agent when the skill doesn't. The `codex` and base layers get the skill change alone, since only Claude Code takes hooks from a settings file wfctl installs.

## Boundaries and Ownership

1. wfctl decides whether an autonomous run may stop. The agent shouldn't decide this, since it's the one stopping, and its own call would be a self-reported result (`wfctl-runs-the-verification.md`).
2. The hook reads that decision from `wfctl status --json` and keeps no list of its own. A second list would drift from the one wfctl keeps (`pipeline-state-is-one-payload.md`).
3. The step that holds the pipeline says whether its hold needs a person. Status adds a fourth `attention` kind, `approval`, ranked after `blocked` and before `manual`. For example, the review past its round cap, where the agent's own sign-off is refused, reports `approval` with the sign-off command. A hold the agent can clear, such as brainstorm waiting on a record, doesn't report it.
4. wfctl counts the hook's sends in its event log, per session. A run long enough to loop is one whose conversation gets compacted partway, which keeps the session but drops what the agent remembered, so a count kept by the agent would reset at that moment. A cleared conversation starts a new session, and its count starts at 0.
5. The user decides who owns a turn by what they type. The `UserPromptSubmit` hook records each prompt as `pipeline` or `user` in the event log, and the Stop hook reads the newest one for its session. A pipeline command, such as `/speckit.plan` or `/start-session`, hands the turn to the pipeline. Any other message keeps it with the user, so they can ask the agent something without the hook dragging it into the next step.

## Key Assumptions to Validate

- [ ] The `UserPromptSubmit` input carries a `prompt` field. Check it against the Claude Code hooks reference and one live run before implement.
- [ ] `wfctl status --json` finishes in under 1 second on a branch with a full spec folder and review records. It took 0.35 seconds on this branch with no spec folder. Time it on a finished branch before implement.
- [ ] Claude Code's own cap of 8 consecutive continuations, reset when Claude calls a tool, doesn't cut in before the hook's cap of 3. Check that a blocked stop followed by a tool call resets it.
- [ ] Two Stop hooks, `session-restart` and `auto-continue`, run in parallel without one undoing the other. The hook lets the stop through above the restart threshold, so only one of them acts.

## MVP Scope

In scope:

1. The `approval` attention kind, set by the review reader on a capped reading that needs a person's sign-off.
2. The `auto-continue` Stop hook and the `prompt` events from `UserPromptSubmit`, installed into the `claude` layer as their own managed entries.
3. The 3-send cap, measured with a digest of `current`, `next_command`, each step's and sub-step's state, and each step's `progress` count. The digest leaves out the reason text, since a failed verify names a new commit there each time.
4. The orchestrate skill change, so a finished step starts the next command in the same turn.

Out of scope:

1. Hooks for the `codex` and `bob` layers.
2. Any change to which holds the agent can clear by itself.

## Not Doing (and Why)

- The hook reads each step's reason and decides which ones need a person. We didn't choose this because the hook would become a second judge, with a list that drifts from wfctl's.
- Leaving holds that need a person to the cap. Every sign-off would cost 3 wasted turns, and the final message would say "no progress" when the real reason is a sign-off.
- Reading the conversation transcript to find who started the turn. Claude Code's docs say its format is internal and changes between versions.
- Sending the agent back once per turn. An agent that drifts twice in one turn would still stop.
- Pushing the agent on after a user's message. The user would lose the ability to pause a run by talking to it.

## Open Questions

- Should a plain "continue" typed by the user count as a pipeline prompt, so the run keeps going after the agent replies? This goes to clarify.

## Software design decisions

- docs/architecture/design/1009-hold-names-person-approval.md — The step that holds the pipeline names the approval it waits on
- docs/architecture/design/1009-hook-reads-status-output.md — The auto-continue hook reads the status output, not the pipeline code
- docs/architecture/design/1009-turn-owner-from-prompt-hook.md — The prompt hook records who started the turn
