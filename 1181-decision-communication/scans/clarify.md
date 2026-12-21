## Session 2026-12-20

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1181-decision-communication/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Deferred |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the spec said "every shipped skill and command" without saying which folders count.
  Q: Which shipped files does the inventory cover? → A: Option A, skill folders and command files only.
  Basis: derived under auto-approve from `wfctl/agents/`, which holds `skills`, `commands`, `configs`, and `codex`. The last two hold tracker configs and Codex permission rules, with no instruction to ask the user.
  Decided against **B (also every file under `configs` and `codex`)**: those files give an agent no instructions, so every entry would read "doesn't ask" and add noise.
  Decided against **C (every Markdown file under `wfctl/agents/`)**: reference files belong to their skill's folder, which already has one entry, so a second entry would double-count them.
- **Integration & External Dependencies**: SC-002 asked for zero exceptions on skills no other branch owns, and no test can read which branches are open.
  Q: How is ownership of an exception's issue verified? → A: Option A, the test checks the issue format, and the PR review checks ownership.
  Basis: derived under auto-approve. The tests run without tracker access, and the handoff lists each owner by issue.
  Decided against **B (a hard-coded owner allowlist in the test)**: it repeats each exception's issue in a second place, which can drift from the first.
  Decided against **C (the test queries the tracker)**: the suite runs offline in CI and locally, so the test would fail or skip whenever the tracker can't be reached.
- **Constraints & Tradeoffs**: FR-016 asked for recorded grading but didn't say where, and two cases come from private panes.
  Q: Where are the graded transcripts recorded? → A: Option A, sanitized cases in `evaluation/grading.md` in the spec folder, and C5 and C8 in the unpushed state folder.
  Basis: derived under auto-approve from the handoff's rule that C5 and C8 aren't copied to a pushed file until sanitized and the maintainer agrees, and from `wfctl store specs` pushing the spec folder.
  Decided against **B (everything in the spec folder)**: the spec folder is pushed to `specs-trunk`, which would publish the private-derived cases.
  Decided against **C (everything in the state folder)**: the reviewer couldn't read the sanitized grading the criteria ask to be recorded.

### Outstanding

None.

### Deferred

- **Completion Signals**: AC3, AC6, AC8, and AC12 need the maintainer's approval, live runs, or owner agreement. The test plan holds them as E1 to E3, and the PR names them, so no later spec step answers them.
