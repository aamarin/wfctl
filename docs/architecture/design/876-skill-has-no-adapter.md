---
status: proposed
governs: design-method
---

# The testing-strategy skill calls wfctl directly, with no adapter file

## Context

The draft package for #876 split each testing skill in two. The `SKILL.md`
file avoided naming wfctl, and a `references/wfctl-integration.md` file in the
same folder said which wfctl commands to run and held facts about the wfctl
repository itself, such as running `uv run wfctl` in its own checkout.

wfctl installs every shipped skill into every repository that uses it, so an
adapter file would reach those repositories too. `records-hold-testing-policy.md`
already puts each repository's own testing rules in that repository's policy
records.

## Verified

- Ten shipped skills, including `design-passes`, `design-levels`, and
  `architecture-decisions`, call `wfctl arch context` or `wfctl arch-root` from
  their own `SKILL.md`. No shipped skill keeps a wfctl adapter file.
- The draft's `skills/testing-strategy/references/wfctl-integration.md` mixes
  two kinds of content: the wfctl commands to run, and rules that hold only in
  the wfctl repository, such as `uv run wfctl doctor` after `install-skills`.

## Assumed

- Every repository that installs this skill also has wfctl, since `install-skills`
  is how the skill arrives. A repository that copied the skill by hand would
  meet wfctl commands it can't run.

## Direct baseline

Ship the draft as written: a repository-agnostic `SKILL.md`, plus a
`wfctl-integration.md` reference file read whenever the repository uses wfctl.

## Decision

The skill's `SKILL.md` names the wfctl commands it runs, the same way the other
shipped skills do, and the skill folder has no adapter file. Rules that hold
only in the wfctl repository go in wfctl's own policy record, `testing-policy`,
where `wfctl arch context` shows them only to work on wfctl.

## Diagram

```
baseline                                   decision
────────────────────────────────           ────────────────────────────────
SKILL.md (no wfctl)                        SKILL.md (names wfctl commands)
   │ reads                                    │ runs
   ▼                                          ▼
wfctl-integration.md ──────────► wfctl     wfctl arch context
   (wfctl commands                            │ prints
    + wfctl-repo rules)                       ▼
═══ installed into every repo ═══          testing-policy (this repo only)
                                           ═══ installed into every repo ═══
                                              only SKILL.md crosses
```

In the baseline, the wfctl repository's own rules cross the install line into
every repository. In the decision, only the commands cross it, and each
repository's rules stay in its own records.

## Considered

- The draft's adapter file, the direct baseline. We didn't choose it because it
  installs the wfctl repository's own rules into every repository.
- An adapter holding only the wfctl commands, with the wfctl repository's
  rules moved out. We didn't choose it because the commands are part of how the
  skill works, and splitting them into a second file sends the reader to two
  places for one procedure.
- The wfctl commands in the `/testing-strategy` command wrapper instead of the
  skill. We didn't choose it because a skill invoked by name skips the
  wrapper and would run without them.

## Consequences

The `test-planning` and `testing-review` skills (#877, #878, and #879) follow
the same shape, so none of the draft's three adapter files ships.

## Verification

- `uv run wfctl install-skills` installs `testing-strategy` with no file that
  names the wfctl repository's own paths or rules.
- A run of the skill on pfms, a repository that isn't Python, finds no
  instruction it can't follow.

## Log

- 2026-11-28  proposed    — #876 drops the draft's per-skill adapter file
