# A light verify runs between review rounds, and a full verify runs once before the PR
Contexts: evidence-and-derivation, consumer-repo, trackers

## Problem Statement

A branch runs the full test suite once, before its PR opens, and every review round in between runs a light check that takes seconds. wfctl still knows which kind of run passed at which commit, so the PR never opens on a light pass alone.

## Recommended Direction

Today `wfctl status` asks for a full `wfctl verify` after every review fix. In this repository that's about 17 minutes each time, and a branch with three review rounds spends close to an hour waiting on tests that mostly can't fail from a skill-text fix.

A repository now declares a second list, `verify_light`, beside `verify` in `wfctl.json`. `wfctl verify --light` runs it, and `wfctl verify` still runs the full list. wfctl decides when each one is needed:

1. After each review fix, `wfctl status` asks for `wfctl verify --light`.
2. Once every review group has reviewed HEAD, and before `pre-open`, it asks for one full `wfctl verify`.
3. If the full run fails, the agent fixes it, runs the light list, sends the fix through review, and runs the full list again.
4. After the PR opens, every push gets only a light run, since CI runs the full suite on each push.

wfctl never picks tests itself, since it supports any language and each repository already has a way to run a subset. A repository that hasn't declared `verify_light` keeps running the full list every round, and `wfctl check config` and `wfctl verify` both print a notice offering the two choices: declare a light list, or set `verify_light` to an empty list to keep full runs on purpose and turn the notice off. The notice doesn't go in `wfctl doctor`, since `doctor` reports only drift in what wfctl installed.

This repository's own light list runs a new script, `.github/scripts/changed_tests.py`, that picks the tests whose file names match what the branch changed since `main`, plus `ruff`, `mypy`, and the release note and import checks.

## Behavior

After a review fix commits, with `verify_light` declared:

```
next: wfctl verify --light
definition of done  ○  light pass needed at 4f2c1a9 — run `wfctl verify --light`
```

After every review group has reviewed HEAD, with only a light pass:

```
review       ▶  ← current
  full-verify  ▶  light pass at 4f2c1a9; the PR needs a full pass — run `wfctl verify`
next: /full-verify
definition of done  ●  light pass at 4f2c1a9; no full pass at HEAD
```

With a full pass at HEAD:

```
  full-verify  ●  full pass at 4f2c1a9
definition of done  ●  full pass at 4f2c1a9
```

With a PR open and a light pass at HEAD:

```
  full-verify  ●  light pass at 9b1e077; CI runs the full suite on the open PR
definition of done  ●  light pass at 9b1e077; no full pass at HEAD
```

The definition of done row reads only `wfctl.json` and the two records, so it
says which kind passed and never what the PR still needs. The `full-verify` row
says that.

A repository with no `verify_light`:

```
$ wfctl verify
✓ verified — 5 of 5 passed at 4f2c1a9
ℹ wfctl.json declares no verify_light, so every review round runs the full list.
  Declare a light list to run between rounds, or set "verify_light": [] to keep full runs.
```

## Boundaries and Ownership

1. **wfctl records which kind of run passed, and at which commit.** The agent can't report it, because a report that a full run passed is a claim nobody can check. wfctl writes the kind from the list it ran. Each kind keeps its own record file, so a light run can't replace the full pass the PR needs.
2. **The repository decides what a light run checks.** wfctl can't decide it, since the mapping from a changed file to its tests depends on the language and the project layout.
3. **The tracker says whether the branch has an open PR.** wfctl asks it through the same branch lookup the session report already makes. The agent doesn't record it, since its own claim would let it skip the full run. If the tracker gives no answer, wfctl asks for a full run.

## Architecture decisions

- docs/architecture/light-verify-between-review-rounds.md — a light verify runs between review rounds, and a full verify runs before the PR opens
- docs/architecture/open-pr-ends-local-full-verify.md — once the tracker reports an open PR, a light pass at HEAD is enough

## Software design decisions

- docs/architecture/design/935-verify-kinds-in-separate-records.md — a light run and a full run each keep their own record file
- docs/architecture/design/935-light-list-matches-test-names.md — wfctl's own light list picks tests by matching file names to what the branch changed

The `trackers` context makes no structural choice of its own. It reuses the branch lookup the session report already makes, so it has no level-3 record and is answered with `wfctl step none`.

## Key Assumptions to Validate

- [ ] A light run catches most failures a review fix introduces. Check it on this branch: a full run that fails after a passing light run is a miss, and `wfctl timings` shows how often that happens.
- [ ] Name matching on a change to `wfctl/cli.py` stays under a minute. Measure it on this branch, since the #711 replay stopped before it ran.
- [ ] Only one full run happens per branch when nothing fails. Check it with two review rounds that each commit a fix, then read `wfctl timings` and `events.jsonl`.

## MVP Scope

In scope:

1. The `verify_light` key, with `wfctl check config` validating it.
2. `wfctl verify --light`, writing `verify-light.json`, and a `kind` field on the `verify` event.
3. `wfctl status` asking for the light or the full run by where the branch is, including the open-PR case.
4. `check-body` reporting a branch with only a light pass.
5. The notice in `check config` and `verify` for a repository with no `verify_light`.
6. `pre-open`, `opening-a-change`, and the `speckit.implement` wrapper saying that a full pass comes before the PR, and a new `/full-verify` command that the `full-verify` substep under `review` names.
7. This repository's `changed_tests.py` and its `verify_light` list.

## Not Doing (and Why)

- **wfctl picking tests.** Each repository already has a tool for it, and wfctl supports any language.
- **pytest-testmon for this repository.** It doesn't see changes to skill text, which is what most review fixes here change.
- **A separate `wfctl verify-light` command.** Both kinds run a declared list the same way, so `--light` changes only which list runs.
- **The notice in `wfctl doctor`.** `doctor` reports only drift in what wfctl installed, never a repository's own `wfctl.json`.
- **Changing CI.** CI keeps running the full suite on every push.
- **Editing `tests/conftest.py`.** #936 measures why each run is slow and will recommend changes there.

## Open Questions

None. pfms can set an empty light list if it wants a full run every round, since its CI skips the database tests. The user agreed to leave that to each repository.
