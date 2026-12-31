Live scenario evidence stays private, and only fixed results sync

## Goal

A maintainer can run a live scenario without a password, token, or key from their machine leaving it. They can still compare results over time, account for costs, and check old evidence again without paying for the runs twice.

## Context

The live scenario runner in `live_scenarios/` (#1245) saves each attempt: the transcript, the files the agent changed, and a trace of the programs it started with their full arguments. On `main`, the results go in the project's wfctl state folder. On the maintainer's machine, a hook at the end of every Claude Code session commits and pushes that whole folder.

Two things let a secret through on `main`:

1. **A test session inherits most of the user's environment.** The runner removes variables by name, such as those starting with `GH_` or `SSH_`. Any other variable, such as an API key for another service, reaches the session.
2. **Whatever a session wrote gets pushed.** If an agent prints its environment or puts a token in a command, the evidence keeps it as readable text. Git history then keeps it after the file is deleted, so the only full fix is to replace the secret.

This issue first planned to remove secrets from the evidence and then sync it. We built that, and reviews showed that a search can't recognize every realistic secret in an agent's output. On 2026-12-31, the maintainer chose to keep the full evidence on the machine and sync only fixed results.

No live result has been saved yet. The first live run would be the first exposure.

## Visualization

```mermaid
flowchart LR
  E["User's environment"] -- "only what's needed" --> S["Test session"]
  S --> F["Full evidence, on this machine only"]
  F --> C{"Fixed fields only?"}
  C -- yes --> R["Run record"]
  C -- no --> N["Predefined reason and cost"]
  N --> R
  R --> P{"Private repository named and accepted?"}
  P -- yes --> G["Copy sent there"]
  P -- no --> K["Record stays on this machine"]
```

## Scope

In scope:

1. Which environment variables a test session gets.
2. Where full evidence is kept, and who can read it.
3. Which fields a run's record can hold, and where the record can go.
4. How a report shows whether a result was checked again or only recorded.

Out of scope:

1. An agent that prints secrets outside the live scenarios, which #866 covers.
2. Exported conversations and logins copied when a worktree is removed, which #1404 covers.
3. Secrets that any other program writes to the state folder, which #1490 covers. Neither issue waits for the other.
4. A sync service, a backup of the evidence, encryption, automatic deletion, or a search for credentials.

Dependencies: none are left. **No live scenario runs until this issue is merged and verified, and the maintainer approves the run.**

## Decisions and constraints

- Decided by the maintainer on 2026-12-28: this comes before any live scenario run.
- Decided by the maintainer on 2026-12-31: full, unmodified evidence stays in private storage on the machine that ran it. Only predefined, validated results sync.
- Decided by the maintainer on 2026-12-31: a record's costs and results get the same protection as measurements (#1384). If that protection refuses, the record stays on the machine. There's no second privacy check, and costs stay out of public summaries.
- Verified: the measurement sync refuses the state repository, the spec store, and the code repository on every send (`_problem` in `wfctl/evidence/_measure/_sync.py`, 2026-12-31).
- Verified: a record with only fixed fields gives the same result as the full evidence for all 258 saved examples (2026-12-31).
- Verified: removing secrets from evidence changed a check's result in 40 of 1,947 comparisons (2026-12-29). That's another reason to keep the evidence unmodified.
- Assumed: a real session works with the short list of variables and an empty home folder. Only the first live run can show it.

Constraints:

1. The tests use made-up secrets and start no agent session.
2. A message about a field that breaks its rule names the field and never the value.
3. wfctl can't tell whether a repository is private on every Git host. Naming it is the maintainer's statement that it is, as with measurements.

## Acceptance criteria

- [ ] A test session gets only the environment variables it needs, from a short list in the runner. Verified by a test that sets an unlisted variable and finds it missing from the session's environment.
- [ ] Nothing a session wrote leaves the machine. A run's record holds only listed fields, and each one is checked before it's written. Verified by a test that puts a made-up secret in the transcript, a command's arguments, a changed file, error output, and each field Claude Code reports, and doesn't find it in the state folder, the spec folder, or the private repository.
- [ ] If a value fails its check, the record keeps only a predefined reason and the attempt's validated cost, and the runner says so. Verified by a test that makes the check fail partway.
- [ ] The runner's README says where evidence is kept, that nothing is removed from it, that nothing deletes it and how to do so, what a lost machine loses, that a credential in it stays readable by any program under the same account, and what to do about one. Verified by reading it.
- [ ] Full evidence is kept outside every worktree and synced folder, where only the user's account can read it, and no session starts if that can't be done. Verified by a test for each refusal.
- [ ] A report and a comparison say whether each result was recorded or checked again, and results from different versions of the checks are never compared. Verified by tests with the evidence present, missing, and changed.
- [ ] A record goes only to the private repository named for measurements, after the same checks. If none is named, it's refused, or the send fails, the record stays on the machine, and the run's result doesn't change. The public summary has no cost. Verified by a test for each case.

## References

- #1245, the runner and the live runs that wait for this.
- #1384, the private repository protection this reuses.
- `docs/architecture/measurements-stay-private.md`, the record behind that protection.
- #1424 and #1425, the other work some scenarios wait for.

## Changes since filing

- 2026-12-30: checking the rest of the state repository moved to #1490, and the premise about markers was corrected (https://github.com/aamarin/wfctl/issues/1432#issuecomment-8234554381).
- 2026-12-31: the maintainer changed the design from cleaning evidence before it syncs to keeping it on the machine. Criteria 2 to 4 were reworded, and criteria 5 to 7 are new. The title was "Live scenario results never save a secret".

