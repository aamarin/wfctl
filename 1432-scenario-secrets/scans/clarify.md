# Clarify scan: live scenario results never save a secret (#1432)

## Session 2026-12-29

- Verdict: satisfied
- Scanned: spec.md
- Asked: 5 · Answered: 5 · Outstanding: 0 · Deferred: 2
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/spec.md § Clarifications

Nobody was there to answer while this step ran, so each answer is the recommended option. The maintainer can overrule any of them.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Deferred |
| Misc / Placeholders | Clear |

### Findings

- **Domain & Data Model** — FR-005 covered each variable "whose name suggests a secret" and gave no list, so no test could show that it was met.
  Q: Which variable names suggest a secret? → A: A name that contains `TOKEN`, `KEY`, `SECRET`, `PASSW`, `PASSPHRASE`, `CREDENTIAL`, `AUTH`, or `COOKIE`, in any letter case.
  Basis: `design.md` sets the rule by name, and FR-001 already keeps every unlisted variable out of a session. On this machine, the list matches only `GH_TOKEN` and `CLAUDE_CODE_MESSAGING_TOKEN`.
  Decided against **every variable that isn't on the runner's list**: it would also remove ordinary text, such as folder paths, and in the trials that changed 89 of 226 findings.
  Decided against **the same names, but skipping a value that's a file path**: it adds an exception for little gain, since a path removed by mistake can only send a check to the maintainer.
- **Functional Scope & Behavior** — FR-005 didn't say what happens when a login file exists but can't be read. The runner would then search without that value and report the copy as clean.
  Q: What happens when a place that holds a known secret exists but can't be read? → A: Before a session, the run stops. After a session, the attempt isn't stored. A place that doesn't exist holds no secret.
  Basis: AC3 and FR-011, which count anything the runner can't check as not verified.
  Decided against **going on and printing a warning**: the maintainer rejected saving with a warning when the issue was written.
  Decided against **going on with gitleaks alone**: it found 18 of 65 known secrets in the trial.
- **Integration & External Dependencies** — FR-018 didn't say whether the gitleaks and token checks run once or before each attempt. Today, a run goes on after an attempt that can't be saved.
  Q: How often does the runner repeat the gitleaks and token checks? → A: Both run before each attempt, and the token check also runs before each later session. A failure stops the run.
  Basis: `design.md` reads the token again before each session, and User Story 4 says that the maintainer finds out about these problems before paying.
  Decided against **once for each run**: if gitleaks stopped working partway through, every later attempt would be paid for and then discarded.
  Decided against **stopping the run after any attempt that isn't stored**: an agent that commits a token affects only its own attempt, so the others are still worth running.
- **Edge Cases & Failure Handling** — some scenarios have more than one session, and the spec didn't say what happens to the first session's evidence when the second one can't start.
  Q: What happens to an attempt whose first session finished, when a check stops its next session? → A: The runner cleans, verifies, and stores it as an attempt that stopped early.
  Basis: `scenario-results-kept-with-state.md` says that an attempt that stops early still leaves its folder once it's verified.
  Decided against **discarding the attempt**: its evidence was paid for and can still be verified.
  Decided against **checking the token only before the first session**: a later session could then lose its login partway through.
- **Edge Cases & Failure Handling** — User Story 4 has the runner name a public push address, and an address can hold a login such as `https://user:<token>@host/repo`. The runner doesn't read that token as a known secret, so FR-013 didn't cover it.
  Q: How does the runner name a push address that has a login in it? → A: By its host and repository path only.
  Basis: the issue's third constraint, that a message never gives a secret's value.
  Decided against **the full address with the known secrets removed**: the token in the address can be one the runner doesn't know.
  Decided against **only the remote's name**: a remote can have several push addresses, so the maintainer couldn't tell which one is public.

### Deferred

- **Non-Functional Quality Attributes** — how long a search can run before it counts as failed. The plan step sets the limit, since it depends on timing the search on a full attempt. FR-010 already covers what happens when it fails.
- **Completion Signals** — AC3's wording in the issue. The maintainer approved the behavior on 2026-12-29 and asked to see the exact words before the issue changes. That question is open in the session, and the plan doesn't depend on it.
