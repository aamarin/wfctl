Live scenario results never save a secret

## Goal

A maintainer can run a live scenario without a password, token, or key from their machine ending up in the saved results or in the repository the results are pushed to.

## Context

The live scenario runner in `live_scenarios/` (#1245) saves each attempt: the transcript, the files the agent changed, and a trace of the programs it started with their full arguments. The results go in the project's wfctl state folder. If that folder is a Git repository with a remote, a sync sends them there. On the maintainer's machine, a hook at the end of every Claude Code session commits and pushes the whole folder.

Three things let a secret through today:

1. **A test session inherits most of the user's environment.** The runner removes variables by name, such as those starting with `GH_` or `SSH_`. Any other variable, such as an API key for another service, reaches the session.
2. **Nothing checks what gets saved.** If an agent prints its environment or puts a token in a command, the transcript and the trace keep it as readable text.
3. **Nothing checks before the push.** Git history keeps a secret after the file is deleted, so the only full fix is to replace the secret.

No live result has been saved in that folder yet. The first paid run would be the first exposure.

## Visualization

```mermaid
flowchart LR
  E["User's environment"] -- "1: only what's needed" --> S["Test session"]
  S --> C{"2: secrets removed?"}
  C -- yes --> F["State folder"]
  C -- "3: couldn't check" --> N["Nothing saved there"]
  F --> P["Pushed at session end"]
```

## Scope

In scope:

1. Which environment variables a test session gets.
2. Every file an attempt saves: the transcript, the trace, saved copies of changed files, error output, and the notes a person adds.
3. What happens when the check for secrets fails or can't run.

Out of scope:

1. An agent that prints secrets outside the live scenarios, which #866 covers.
2. Whether the state folder's remote is private, which #1358 covers.
3. Exported conversations and logins copied when a worktree is removed, which #1404 covers.
4. Secrets that any other program writes to the state folder, which #1490 covers.
5. A secret in a form nobody can recognize, such as one the agent has rewritten. The documentation says this can still get through.

Dependencies: this waits for the runner to merge in #1245's next PR. **No live scenario runs until this issue is done,** including #1245's first run of all eleven, its reruns for #1190, and #1181's pilot.

## Decisions and constraints

- Decided by the maintainer on 2026-12-28: this comes before any live scenario run, and the first three acceptance criteria are required.
- Verified: the runner drops variables by prefix and passes the rest (`_DROPPED` in `live_scenarios/fixtures/_repository.py` on #1245's branch at 7b9da665, 2026-12-28).
- Verified: the trace keeps up to 65,536 characters of each argument, with nothing removed (`RECORDER` in `live_scenarios/_starts.py`, same commit and date).
- Verified: a Claude Code login token stays in the session's environment if the user has set one, since the session needs it to sign in (same commit and date).
- Verified: replacing a secret with a marker can change a check's result. It did in 40 of 1,947 comparisons on the saved examples (2026-12-29). A check whose result changes waits for the maintainer.

Constraints:

1. The tests use made-up secrets and start no agent session.
2. The checks run on the same content that's saved, so rechecking a saved attempt gives the same result as the first check.
3. A message about a removed secret gives its variable name or its kind, never its value.
4. Results stay out of the synced folder until they've been checked, since a sync can run at any moment.

## Acceptance criteria

- [ ] A test session gets only the environment variables it needs, from a short list in the runner. Verified by a test that sets an unlisted variable and finds it missing from the session's environment.
- [ ] Known secret values and common token formats are removed from every file an attempt saves before it reaches the synced folder. Verified by a test that puts a made-up secret in the transcript, a command's arguments, a changed file, and error output.
- [ ] If that check can't run, nothing the session produced is saved in the synced folder, and the runner says so. The run's record keeps only a predefined reason and the attempt's validated cost, with no text from the session. Verified by a test that makes the check fail partway.
- [ ] The runner's README says what is removed, what can still get through, and what to do if a secret is saved. Verified by reading it.

## References

- #1245, the runner and the live runs that wait for this.
- `docs/architecture/scenario-results-kept-with-state.md`, the record that puts results in the state folder.
- #1424 and #1425, the other work some scenarios wait for.

## Changes since filing

2026-12-30: checking the rest of the state repository moved to #1490, and the premise about markers was corrected (https://github.com/aamarin/wfctl/issues/1432#issuecomment-8234554381).

