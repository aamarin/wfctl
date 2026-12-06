# Clarify scan: Store the state dir when a worktree is removed

## Session 2026-12-05

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/982-store-state/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Resolved |

### Findings

- **Edge Cases & Failure Handling**: the spec didn't say what happens when two
  stores run at once, such as the removal hook and `sync.sh push` from Claude's
  `SessionEnd` hook.
  Q: How do two stores running at once behave? → A: No lock of wfctl's own. The
  run that loses to git's lock prints `⚠ another Git process is using the state
  dir, so nothing was stored. Run `wfctl store state` again in a moment` and
  exits 1, and the next run sends what it missed (FR-012).
  Basis: the maintainer chose A in the session, and added the diagnostic line.
  Decided against **B (a wfctl lock file, as the spec store has)**: it keeps two
  wfctl runs apart, but the collision is with `sync.sh`, which wouldn't take it.
  The maintainer filed #993 to add the lock together with routing `sync.sh push`
  through `wfctl store state`.
  Decided against **C (wait and retry on git's lock)**: git's lock covers one
  command at a time, so another run can still start between a commit and its
  rebase, and the retry only delays the same warning.
- **Interaction & UX Flow**: the spec gave no line for a run with nothing new to
  commit that pushes commits an earlier run left unpushed.
  Q: What does that run print? → A: `✓ pushed N commits to <upstream> (<short
  sha>)`, exit 0 (FR-004, FR-006).
  Basis: the maintainer accepted the wording in the session, after dropping
  "earlier" from the suggestion.
  No options offered — short answer.
- **Integration & External Dependencies**: the spec gave refused credentials a
  separate line from an unreachable remote.
  Q: Should refused credentials get their own line? → A: No. Every failed fetch
  or push prints one line carrying git's reason, and wfctl doesn't sort failures
  by matching git's error text (FR-007).
  Basis: the maintainer, in the session, since git's reason already says whether
  it was the network or the credentials.
  No options offered — short answer.
- **Edge Cases & Failure Handling**: the spec treated a state repository on a
  detached `HEAD` like a branch with no upstream.
  Q: What happens when the state repository isn't on a branch? → A: wfctl
  changes nothing, prints `⚠ the state dir isn't on a branch, so wfctl didn't
  touch it`, and exits 1 (FR-004).
  Basis: the maintainer chose A in the session.
  Decided against **B (commit anyway and warn that nothing was backed up)**: the
  commit would belong to no branch, has nowhere to push, and is hard to find once
  the user switches back to `main`.
- **Misc / Placeholders**: the commit message's `<branch>` and `<hostname>` had
  no stated value when there's no branch or the hostname can't be read.
  Q: What does the commit message name then? → A: `no branch` and `unknown host`
  (FR-013).
  Basis: decided by the agent under auto-approve, which the maintainer turned on
  during the session. It changes only the text of a commit message, and nothing
  in the issue or the design records speaks to it.
  No options offered — short answer.
- **Constraints & Tradeoffs**: the maintainer asked whether the rebase belongs
  before the push at all. The spec already said to fetch and rebase before
  pushing, and the answer confirmed it, so the spec didn't change.
  Q: Fetch and rebase before every push, or push first and rebase only on a
  rejected push? → A: Fetch first and rebase.
  Basis: the maintainer, in the session.
  Decided against **push first, rebase on rejection**: it saves one network call
  when nothing changed, but needs a second path and has to recognize git's
  rejected-push message by its text.
  Decided against **merge instead of rebase**: `sync.sh pull` rebases, and
  rebasing over wfctl's merge commits would flatten them into a tangled history.
  Decided against **one branch per machine**: nothing would need combining at
  push time, but reading another machine's state would need it anyway, and
  `sync.sh` would have to change.

### Outstanding

None.

### Deferred

- **Constraints & Tradeoffs**: FR-007 drops the failure classification that
  `docs/architecture/design/982-state-store-shares-git-basics.md` lists among
  the git basics the state store reuses. The state store still reuses the
  no-prompt environment, the network timeout, the git runner, and the remote
  check the tests patch. The plan step should say so and decide whether the
  record needs an amendment.
