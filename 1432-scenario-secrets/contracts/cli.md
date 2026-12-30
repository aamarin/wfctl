# Contract: what the command prints

The commands and their arguments don't change. The exit codes keep their meanings, and a run that stops before a session gives 2.

## The plan

One line is added:

| State repository | The line |
| --- | --- |
| Every push address is private | `Results go to: <owner>/<repo>, which GitHub reports as private` |
| No push address | `Results stay on this machine, since the state folder has nowhere to push` |
| Anything else | `Results can't be stored: <host>/<path> <why>` |

Without `--start`, a problem is printed and nothing starts. An address is always shown as its host and path, never with a login.

## Problems that stop a run

| Problem | The message says |
| --- | --- |
| gitleaks is missing | How to install it |
| gitleaks misses the made-up token | That it can't be relied on, and its version |
| A push address is public, isn't on GitHub, or can't be checked | The address and which of the three it is |
| No Claude token, or less than an hour left | To sign in again |
| A login file can't be read | The file's path, and none of its text |
| `setpriv` or `strace` is missing | How to install it |

If one of these appears partway through a run, the attempts already stored stay, and the run stops.

## After an attempt

| What happened | The line |
| --- | --- |
| Stored, nothing removed | As today |
| Stored after a removal | `<name> had secrets removed: GH_TOKEN` |
| Not stored | `<name> wasn't saved: <the reason in plain words>. Cost: <cost or unknown>` |

An attempt that isn't stored prints nothing from its files, and no error text.

## `recommend`

It searches the note first. If the note holds a secret, or the search can't finish, it saves nothing, says which of the two it was, and exits with 2.
