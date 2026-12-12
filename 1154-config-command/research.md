# Research

## R1: Where the override is applied

- **Decision**: one function in `wfctl/evidence/_overrides.py` takes the resolved groups and the override data, and returns the groups with each value's source.
- **Rationale**: `design/1154-override-applied-once.md`.
- **Alternatives considered**: merging into the `wfctl.json` data before validation, rejected in that record.

## R2: The name of the model field

- **Decision**: keep `model` in `Reviewer` and `run.json` as it is, meaning `claude` or `codex`, and add `requested_model`, such as `sonnet`.
- **Rationale**: run records, the roster, and the panel skill already read `model`. The command calls the same value an agent (`-a`).
- **Alternatives considered**: renaming `model` to `agent`, which breaks run records already on disk.

## R3: Which model names wfctl accepts

- **Decision**: `claude` takes `sonnet`, `opus`, `haiku`, and `fable`. `codex`, `bob`, and `copilot` take none, since their model is set in the trunk's `review.commands`.
- **Rationale**: these are the names Claude Code takes when it starts a helper, and spec edge case 5 refuses an unknown model, so the list is closed. The table has an entry for every agent `install-skills` knows (`agent-facts-stay-per-context`).
- **Alternatives considered**: any name, which turns a typo into a failed review.

## R4: How the guard asks

- **Decision**: the hook returns Claude Code's `ask` decision for a lone, plain `wfctl config review` write in default, accept-edits, or plan mode. It refuses every other write. Reads pass.
- **Rationale**: an `ask` rule matches by prefix, so it would prompt on reads too. `_spec_root_refusal` in `guard/_hook.py` already asks this way.
- **Alternatives considered**: a `Bash(wfctl config review:*)` rule, rejected in `local-review-overrides`.

## R5: What the command itself refuses

- **Decision**: a write refuses under Codex and Bob Shell, and under Claude Code when the guard hook is missing (`_refuse_unprotected`). Any other shell needs a terminal (`_at_terminal`).
- **Rationale**: Codex runs no guard, so the command is the only check there. A Copilot shell has no marker and no guard, and the terminal check refuses it without having to detect it.

## R6: How the guard finds a write to the file

- **Decision**: refuse a command that isn't read-only and whose unquoted text names `.git/wfctl` or `wfctl/config.json`.
- **Rationale**: it covers T1 from the main checkout and from a linked worktree. A file tool or a script can still edit the file (T2), which the record accepts.

## R7: What `--unset` removes

- **Decision**: with a group, that group's override at the scope. With `-a`, that agent's only. With no group, every override at the scope. `-u` with `-m` or `-c` is refused.
- **Rationale**: FR-007 says it removes what the command names, and `-m` and `-c` take a value that `--unset` has no use for.

## R8: An override file wfctl can't read

- **Decision**: every command that needs the panel stops and prints the file's path, for the user to delete in their own terminal. That includes `--unset`.
- **Rationale**: the file never falls back to the committed panel, and wfctl can't tell which scope a broken file holds.

## R9: The source wfctl names for a default

- **Decision**: `--show-origin` prints `wfctl.json` for a count the committed configuration gives, including the default a group gets when the file lists no reviewers.
- **Rationale**: FR-002 names three sources.
