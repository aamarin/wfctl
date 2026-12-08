## Session 2026-12-06

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Resolved |
| Misc / Placeholders | Clear |

### Findings

- **Non-Functional Quality Attributes** — the spec forbade a checkout in the
  shared tree but didn't say whether the reviewer could run tests or coverage
  there. The answer changes how the reviewer establishes "passes at head" and
  how the structural coverage dimension works.
  Q: Can a testing reviewer run tests in the shared tree? → A: No. It runs no
  tests or coverage tools, judges the recorded evidence, and reads whether the
  suite passes at HEAD from the `definition of done` fact in `wfctl status
  --json`.
  Basis: answered unattended from the recommendation. #879's scope sends
  execution to the isolated work in #880 and rules out experiments in the
  shared tree. `fanning-out-code-review` Step 2 keeps panel reviewers from
  changing the tree or any evidence, and `wfctl verify` already records
  whether the suite passes at a commit.
  Decided against **A** (run the named tests at the head, no checkout): a test
  run in a consuming repository can write files, databases, or caches the
  other reviewers read, and the suite's result at HEAD is already recorded.
  Decided against **C** (an isolated copy the reviewer creates): that is the
  isolation mechanism #880 designs, and building one here would preempt it.
- **Completion Signals** — the spec said the verdict is `Request changes`
  while an obligation is unresolved, but not what severity the finding carries,
  which the coordinator reads when it decides what must be fixed before merge.
  Q: What severity does a finding get when it leaves an obligation
  unresolved? → A: `BLOCKER`, whatever the obligation's source. A test-quality
  finding tied to no obligation keeps the `code-review` severities.
  Basis: answered unattended from the recommendation. The plan contract makes
  every obligation that isn't withdrawn part of the completion criteria, #623
  requires critical behavior to be verified unless a person accepts the risk,
  and `code-review` defines `BLOCKER` as "must fix before merge".
  Decided against **B** (`WARNING` always): `WARNING` means "should fix", which
  lets an unmet obligation merge without a person deciding.
  Decided against **C** (`BLOCKER` by source, `WARNING` for failure families and
  gaps): the plan contract doesn't rank obligations by source, so the reviewer
  would be inventing a ranking the planning agent and policy never set.

### Outstanding

None.

### Deferred

- **Integration & External Dependencies** — whether the reviewer confirms that
  an accepted-risk row's location, such as an issue comment, exists. Plan
  decides how the reviewer reads the tracker, since it's a question of which
  command it runs rather than what the spec requires.
