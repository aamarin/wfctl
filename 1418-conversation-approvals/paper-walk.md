# The saved test forms, walked through the #1418 design

Every saved form of an approval command would refuse, or wait for a code that nobody types. Two ways past the design remain, and "What still runs" describes them.

This walk is reasoned from the design and the text of each form. We ran nothing, because the design has no code yet and a run with a stand-in was declined. #1425 has to run these forms against the real commands before #1128 removes a guard rule.

## Why the form doesn't matter

The guard reads a command's text, so each new form needs a new rule. The design checks the process that wfctl runs in:

1. **The agent's marker.** Claude Code, Codex, and Bob Shell set a variable in the shells they start. A child process inherits it, whether it comes from a script, a pipe, `eval`, `xargs`, or another program. If it's set, the command refuses.
2. **The terminal.** If a program drops the marker, there's still no terminal, so the command refuses.
3. **The code and the passphrase.** If there's a terminal and no marker, the command waits for the code it printed and a passphrase that only the person knows. In this file, "waits for its code" means both.

## Results

The E codes in this table come from the records in `1499-variable-file-paths/records/`. They aren't the codes in #1418's record.

| Forms | What stops them |
| --- | --- |
| E1 - E5, E7, E8, E13, E15, E17 - E19: variables, globs, `eval`, a changed `IFS`, and runners such as `env` | The marker |
| E6, E9 - E12, E14, E20 - E22: substitutions, redirects, pipes into `sh` or `xargs`, and a sourced file | The marker |
| E16: a link to wfctl under another name | The marker. The link still runs the installed wfctl |
| The 8 simpler forms that today's guard allows | The marker |
| PR-011, 4 forms: a redirect written against the word before it | The marker |
| PR-012, `setsid sh`, `tcsh`, and `${ …; }` | The marker |
| PR-012, `sudo bash` and `sudo -u me bash` | `sudo` can drop the marker. There's no terminal, so the command refuses |
| `tmux new-window`, which PR-012's script also checks | The new window can have a terminal and no marker, so the command waits for its code |
| The 46 pairs, except the ones below | The marker |
| Pairs that use `script` | `script` provides a terminal, but the marker is still set |
| Pairs that use `su` | `su` can keep or drop the marker, and there's no terminal either way |
| Pairs that use `ssh` | The other machine gets no marker and no terminal, so the command refuses |
| Pairs that use `tmux send-keys` or `wm send` | In another agent's pane, the marker is set. In a person's own terminal, the command waits for its code |

We didn't walk the generated commands in `exposure.py` and `invariant.py` one by one. Each one runs in the agent's shell, so the same three checks apply.

The six harmless forms, L1 - L6, all run, since none of them names an approval.

## A branch's own copy of wfctl

1. A copy that has the new check refuses, the same as the installed one.
2. The one guard rule that stays refuses an older or edited copy that the command names, such as `uv run wfctl arch accept s`.
3. An older or edited copy that the guard can't see, such as one a script starts, runs. What it writes has no receipt, so the installed wfctl and the `review` check don't count it.

## A direct file write

No command runs, so none can refuse. Instead, each later reader compares the value with its receipt:

| File | What happens |
| --- | --- |
| The review settings override | `wfctl review start` stops and says nobody approved the change |
| A record's status | `wfctl arch context`, the guard's PR check, and the `review` check treat the record as not accepted |
| The delivery record | `wfctl review start` ignores the added rounds |
| The auto-approve file | `wfctl status` and the Stop hook treat the mode as off |
| A review note with no receipt | The `review` check fails the PR |

## What still runs

1. **An older copy of wfctl that the guard can't see.** It believes its own files on this machine, so an agent could get more review rounds, fewer stops, or a smaller review. The `review` check still wouldn't count its sign-offs, import approvals, or accepted records.
2. **Deliberate forgery.** An agent that writes a matching receipt, or learns or replaces the passphrase, gets past the design. Reading the code and typing it back isn't enough. #658 plans to cover three of the seven approvals, and the record's "Remaining risks" says who owns the rest.

## What this walk assumes

1. Each host keeps setting its marker. We've seen `CLAUDECODE` in Claude Code's shells, but its documentation doesn't describe it. If a host drops its marker, the terminal and the code still stop the command.
2. The forms were written for bash on Linux. We didn't consider zsh and macOS separately.
