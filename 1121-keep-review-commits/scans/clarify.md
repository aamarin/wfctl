# Clarify scan: #1121

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/spec.md § Clarifications

The agent answered all four questions from the spec, the design, and a check of Git's behavior. Nobody was asked, and the maintainer can overrule any of them.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Deferred |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — FR-003 leaves out what `main` has, and FR-005 kept every old head, so a head merged between two removals broke one of them.
  Q: Does the new bundle keep a head that has reached `main` since? → A: No. It drops out and is listed as on `main`.
  Basis: the maintainer's constraint to leave out history `main` has. In a throwaway repository, Git left such a head out of the bundle on its own.
  Decided against **keeping it**: Git would need `main`'s history in the bundle, and any clone of `main` already has the commit.
- **Functional Scope & Behavior** — the spec didn't say what happens to an old bundle when nothing needs keeping.
  Q: What happens to it? → A: It stays as it is, and wfctl still updates the list.
  Basis: deleting bundles is out of scope (#932), and SC-002 wants every head listed.
  Decided against **deleting it**: that's cleanup, which #932 decides.
- **Domain & Data Model** — a head the clone lost but the old bundle holds fit both missing and kept.
  Q: Which state does it get? → A: Kept, since a restore still works.
  Basis: the issue's goal is that the commit can still be read.
  Decided against **missing**: an analysis would treat a commit it can restore as lost.
- **Edge Cases & Failure Handling** — the spec didn't say what the old heads' state is when the new bundle fails.
  Q: What state do they get? → A: Kept if wfctl could read the old bundle, and not kept if it couldn't.
  Basis: FR-006 leaves the old bundle unchanged, so what it held is still there if Git can read it.
  Decided against **not kept in both cases**: the list would report commits as lost that a restore returns.
  Decided against **copying the states from the old list**: that list may describe a bundle that has since been damaged.

### Deferred

- **Constraints & Tradeoffs** — whether the bundle is built in a temporary repository or with temporary refs in the clone. The maintainer is deciding it on `1121-bundle-built-in-scratch-repo.md`, and only FR-017 depends on it.
