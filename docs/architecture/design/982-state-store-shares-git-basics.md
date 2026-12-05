---
status: accepted
governs: session-continuity
---

# The state store reuses the spec store's git basics

## Context

`state-commit-needs-own-repo.md` has wfctl commit and push the state dir when a
worktree is removed. The removal hook already commits and pushes the spec dir
through `wfctl/_spec_store.py`, and that module has solved four problems the
state store meets again:

1. git and ssh must never wait on a password or a host key prompt, since nobody
   is at the terminal during a removal.
2. A fetch or push that hangs has to time out.
3. A failed fetch or push is reported as "couldn't reach origin" only when git
   said so, and as an access problem when the credentials were refused.
4. Every fetch and push first asks `_check_remote`, which the test suite
   replaces so that a test can't reach the developer's real remote.

The state store differs in what it commits and how it catches up with the
remote. It commits everything in the repository, not one branch's folder, and
it rebases onto the upstream like the user's sync script, where the spec store
merges. That policy is the state store's own.

## Verified

- `wfctl/_spec_store.py:28` `_quiet_env` sets `GIT_TERMINAL_PROMPT=0` and adds
  `BatchMode` to the ssh command git would have used.
- `wfctl/_spec_store.py:453` `_NETWORK_TIMEOUT = 60`, used on every fetch and
  push.
- `wfctl/_spec_store.py:466` and `:472` `_UNREACHABLE` and `_REFUSED_ACCESS`,
  read by `_network_failure` at `:872`.
- `wfctl/_spec_store.py:479` `class _Git` runs `git -C <root>` with that env
  and returns failures instead of raising.
- `tests/conftest.py:238` patches `wfctl._spec_store._check_remote` in every
  test.
- `wfctl/session/_spec_copy.py:18` already imports from `wfctl._spec_store`, so
  session code depending on it adds no new direction between contexts.
- `wfctl/cli.py:2233` `_record_span` is the removal hook's last write to the
  state dir, so storing the state after it includes the span event.

## Assumed

- Making these names public in `_spec_store.py` doesn't add a line to the
  import check's baseline. Running `.github/scripts/check_imports.py` on the
  change would show it.
- `git rebase` applies the state repo's `merge=union` rule to `*.jsonl` files,
  so two machines that appended to one event log don't conflict. A test with
  two clones appending to one file would falsify it.

## Direct baseline

A new module, `wfctl/session/_state_store.py`, holds its own copy of the four
pieces above: a ten-line env function, a timeout constant, the two lists of
git's error phrases, and a small git runner. `_spec_store.py` doesn't change.
The test suite gets a second autouse fixture that patches the new module's own
remote check.

## Decision

`wfctl/session/_state_store.py` holds the state store's policy: the check that
the repository's top folder is the state dir or `$XDG_STATE_HOME/wfctl`, `git
add -A`, the commit, the fetch and rebase, the abort on a conflict, and the
push. It reuses the four git basics from `_spec_store.py`, which makes them
public under names without the leading underscore. `_check_remote` is called
through the module, so the test suite's existing patch covers both stores.

## Diagram

```
          baseline                               decision

stable    ┌─────────────┐                        ┌─────────────┐
          │ _spec_store │                        │ _spec_store │
          │ env, Git,   │                        │ git_env, Git│◄─┐ uses
          │ remote check│                        │ remote check│  │
          └─────────────┘                        └─────────────┘  │
════ evidence → session continuity (R6) ═══════════════════════════╪════
volatile  ┌──────────────┐                       ┌──────────────┐ │
          │ _state_store │                       │ _state_store │─┘
          │ own env, Git,│                       │ (new)        │
          │ remote check │                       └──────────────┘
          │ (new)        │
          └──────────────┘
          conftest patches 2 remote checks       conftest patches 1
```

The decision adds one arrow, from `_state_store` to `_spec_store`, and removes
one copy of each of the four git basics. The change it absorbs is a fix to how
wfctl runs git unattended, such as a new phrase git prints for an unreachable
host. In the baseline that fix has to touch two modules and two test fixtures,
and missing the second leaves one store hanging or misreporting. In the decision
it touches one.

## Considered

- Copy the git basics into the new module. This is the direct baseline. We
  didn't choose it because the test guard on remotes would cover the new store
  only if someone remembered to add a second fixture, and a missed one lets a
  test push to the developer's real state repo.
- Give `_spec_store.store` a whole-repo, rebase mode. We didn't choose this
  because the spec store merges and commits one branch's folder on purpose, and
  two policies behind flags in one function couple their next changes.
- Move the git basics into `wfctl.core`. This is equally sound and leaves
  neither store depending on the other. We didn't choose it now because it
  moves code the spec store's tests patch by path, and that move belongs with
  the spec store's own move into its context.

## Consequences

The state store depends on the spec store's module, so a change to those four
names touches both stores, which is the point. The test guard for commits is
new either way: the existing patch covers a push, and a commit in the real
state repo needs its own autouse fixture that refuses a state repo outside the
test's `tmp_path`.

## Verification

- A test that stores state in a fixture repo whose remote is outside `tmp_path`
  fails through the existing `_check_remote` patch.
- `.github/scripts/check_imports.py` passes with no new baseline line.
- A two-clone test appends to the same `.jsonl` file in each, stores from both,
  and finds both lines on the remote.

## Log

- 2026-12-05  proposed  — #982, where the state store's code lives and what it reuses
- 2026-12-05  accepted  — Andre, in the #982 brainstorm session on 2026-12-05
