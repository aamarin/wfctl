# The saved test forms, walked through the #1418 design

> **No longer part of #1418.** On 2027-01-01, enforcing approvals on every path moved to #1537. This walk describes an earlier design and is kept as history.

Every saved form of an approval command would refuse. Two ways past the design remain, and "What still runs" describes them.

This walk is reasoned from the design and the text of each form. We ran nothing, because the design has no code yet and a run with a stand-in was declined. #1425 has to run these forms against the real commands before #1128 removes a guard rule.

## Why the form doesn't matter

The guard reads a command's text, so each new form needs a new rule. In this design, the protected command never acts. It refuses and names the request command, whoever runs it. The action runs only inside the approval tool, after the person says yes at Claude Code's prompt or in wfctl's form.

## Results

| Forms | What stops them |
| --- | --- |
| Every form that starts the installed wfctl: the E forms in `1499-variable-file-paths/records/`, the 8 simpler forms, PR-011, PR-012, and the 46 pairs | The command never acts, so the shell, runner, link, or terminal that started it makes no difference |
| Any form that starts another copy of wfctl | See the next section |

The six harmless forms, L1 - L6, all run, since none of them names an approval.

## A branch's own copy of wfctl

1. A copy that has the new check refuses, the same as the installed one.
2. The one guard rule that stays refuses an older or edited copy that the command names, such as `uv run wfctl arch accept s`.
3. An older copy that the guard can't see, such as one a script starts, runs. What it writes has no receipt, so the installed wfctl and the `review` check don't count it.

## A direct file write

No command runs, so none can refuse. Instead, each later reader compares the value with its newest receipt:

| File | What happens |
| --- | --- |
| The review settings override | `wfctl review start` stops and says nobody approved the change |
| A record's status, or a deleted record | `wfctl arch context`, the guard's PR check, and the `review` check treat the change as not approved |
| The delivery record | `wfctl review start` ignores the added rounds |
| The auto-approve file, including one put back after the mode was turned off | `wfctl status` and the Stop hook treat the mode as off |
| A review note with no receipt | The `review` check fails the PR |

## What still runs

1. **An older copy of wfctl that the guard can't see.** It believes its own files on this machine, so an agent could get more review rounds, fewer stops, or a smaller review. The `review` check still wouldn't count its sign-offs, import approvals, or accepted records.
2. **Deliberate forgery.** An agent that writes a matching receipt, starts the approval tool by hand with a call it wrote, or answers the prompt with its own program, gets past the design. #658 plans to cover three of the seven approvals, and the record's "Remaining risks" says who owns the rest.

## What this walk assumes

1. No protected command keeps an older path that still acts. #1425 has to test that for each one.
2. The forms were written for bash on Linux. We didn't consider zsh and macOS separately.
