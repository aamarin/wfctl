# Research: restart-send-misfire

## R1: How the restart checks whether `wfctl end` would refuse

- Decision: `decide` takes a `find_holder` callable, run only on the branch that
  begins a restart. `run_hook` builds it from `session_open_for(state_dir,
  presented_identity(environ.get("WFCTL_SESSION_ID"), environ), branch)`. A
  predicate in `wfctl.session`, `end_refuses(holder)`, returns true for `"none"`
  and `"other"`, and `end_cmd` calls it in place of its two inline checks.
- Rationale: `docs/architecture/design/1107-restart-checks-end-refusal-first.md`.
  The hook reads the same identity `wfctl end` reads, through the same
  function, so the two give the same answer for each of the four holder states.
- Alternatives considered: the four in that record's `Considered` section.

`end_cmd` keeps two different messages. `"none"` prints `_NO_SESSION` and
`"other"` prints `_HELD_ELSEWHERE`, and FR-007 in #200 says why those stay
apart. So the predicate decides whether `end` refuses, and `end_cmd` still picks
the message from the relation.

## R2: Where the holder check sits relative to the subagent check

- Decision: before `find_children`, on the same begin branch (FR-010).
- Rationale: the subagent notice names `/end-session restart`, which `wfctl end`
  refuses for a conversation with no session open (spec Clarifications).
- Alternatives considered: after `find_children`, which shows a notice whose
  advice fails.

## R3: How `workmux send` delivers text, and what keeps the slash-command menu out

Findings so far, from the workmux 0.1.286 binary and its help text:

1. The binary carries the tmux commands `load-buffer`, `paste-buffer`, and
   `send-keys`. So `workmux send` pastes the text from a tmux buffer and then
   sends keys, most likely Enter, instead of typing each character.
2. `workmux send --skill NAME` invokes a skill "in the agent's own syntax":
   `/NAME` in Claude Code. Whether it uses a different delivery from plain text
   isn't stated.
3. `workmux send --wait` confirms the agent showed activity within 5 seconds.
   It doesn't say which command ran.

The issue guessed that the menu completed typed keystrokes. Finding 1 points to
a different cause with the same result. After a paste, the input box holds
`/end-session restart` and the slash-command menu is open on the command name.
The Enter key press then selects whichever entry the menu has highlighted. If
that entry was `/start-session`, the pane ran `/start-session restart`. This is
unconfirmed.

- Decision: open. It's chosen in implementation from walkthrough C8 in
  `test-plan.md`, which tries these candidates in order and keeps the first
  that runs exactly the sent command 5 times out of 5:
  1. `workmux send --skill end-session restart`, and `--skill` for
     `start-session`.
  2. Plain text with a trailing space or newline, if workmux keeps it, so the
     menu closes before Enter.
  3. Any option a newer workmux offers to close the menu or submit without it.
- Rationale: FR-006 keeps the send inside `workmux send`
  (`a-client-attaches-to-a-runtime-it-never-owns.md`), so driving tmux
  directly isn't a candidate.
- Alternatives considered: `tmux send-keys Escape` before Enter. We didn't
  choose this because it drives the pane without going through workmux.
- If no candidate passes: User Story 2 doesn't ship, the PR references #1107,
  and a follow-up issue tracks the gap (spec Clarifications).

This session couldn't start a scratch Claude Code pane, since the host denied
the command. C8 runs in implementation, by the agent if the host allows it, or
by the user otherwise.

## R4: `/clear` through the same delivery

- Decision: `/clear` and `/start-session` get the same delivery as `/end-session
  restart`. `/clear` is a built-in command, so `--skill` may not apply to it.
  C8 checks `/clear` on its own and keeps plain text for it if `--skill` refuses
  it.
- Rationale: FR-006 covers every text the restart sends.
