# Research: An unanswered question stops an unattended run

## R1. Where the agent's message comes from

- **Decision**: read `last_assistant_message` from the Stop hook's input.
- **Rationale**: Claude Code documents the field, and it's in the input the hook
  already parses.
- **Alternatives considered**: the transcript file. Its format is internal and
  changes between versions.

## R2. What counts as a question

- **Decision**: a question mark anywhere outside closed code blocks, inline code,
  links, and URLs.
- **Rationale**: in 117 recorded stops where the hook sent the agent on, 54
  messages had one, and every one read was a real question. In a #434 session,
  the question sat above a list of options, so checking only the last paragraph
  would have missed it.
- **Alternatives considered**: only the last paragraph, only the last character,
  and a model call. The record gives the reasons against each.

## R3. How the hook knows the hold is an open question

- **Decision**: `attention.kind` is `approval` and `attention.detail` starts with
  the shared constant `WAITING`.
- **Rationale**: the hook, plain `wfctl status`, and `_approval` use one constant
  from one install, and no new payload key is needed. The other `approval`
  details are commands.
- **Alternatives considered**: a new `attention` kind, which changes the contract
  every reader of the payload depends on. A new field on the report, which would
  be a second answer to the question `attention` already answers.

## R4. Which prompts aren't replies

- **Decision**: `/start-session`, `/end-session`, and text starting with
  `<task-notification>` or `[SYSTEM NOTIFICATION`.
- **Rationale**: the restart worker types the first two, and `/clear` is handled
  by Claude Code itself. The two openings are the ones
  `wfctl/session/_restart.py` already describes. On this machine, 328 subagent
  reports and 111 `/end-session` prompts went through the prompt hook.
- **Alternatives considered**: treating every prompt as a reply, which lets a
  restart close the question.

## R5. Branches that share a state folder

- **Decision**: both events carry `branch`, and an event without one counts for
  nothing.
- **Rationale**: `WFCTL_STATE_DIR` can hold several branches' events. No older log
  has a `question` event, so there's nothing to stay compatible with.
- **Alternatives considered**: matching on session. A restart starts a new one.
