# Clarify scan

## Session 2026-12-08

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1057-writing-an-issue-skill/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Non-Functional Quality Attributes** — the spec said the skill never files a security finding on a public tracker, but wfctl's tracker layer can't tell whether a tracker is public.
  Q: How does the skill decide whether it may file a security finding? → A: The repository declares it in its committed `wfctl.json`, off by default, and `install-skills` sets it from a flag or by asking when it runs attended.
  Basis: the maintainer chose it in conversation on 2026-12-08, adding that the setting is made at install, then chose `wfctl.json` over the tracker config because the tracker config is gitignored.
  Decided against **Never file them**: the maintainer wants a private repository such as PFMS to be able to file security findings, and this option rules that out for every repository.
  Decided against **Ask the tracker**: it needs a second new tracker verb, and a wrong answer from it would publish an exploit.
- **Interaction & UX Flow** — the spec said the skill updates an issue body when a later comment changes its direction, without saying when the agent does it.
  Q: When does the agent add a "Changes since filing" entry? → A: In the same step it posts a comment that changes the issue's direction, or when the user asks. It never goes back through older issues on its own.
  Basis: the maintainer chose the recommended option in conversation on 2026-12-08.
  Decided against **Whenever it reads an issue**: it would edit issues nobody asked the agent to touch, which is an outward write with no request behind it.
  Decided against **Only when asked**: the pattern in PFMS #1415, where the body falls behind its comments, keeps happening whenever nobody remembers to ask.
- **Constraints & Tradeoffs** — the spec let the agent search again with other words, with no bound.
  Q: How many searches per draft before the agent files anyway? → A: Up to 3, and the report lists every search.
  Basis: the maintainer chose the recommended option in conversation on 2026-12-08.
  Decided against **Exactly 1**: a duplicate worded differently from the draft gets missed.
  Decided against **Agent decides**: an unattended run would have no bound on how many searches it runs.

### Outstanding

None.

### Deferred

- **Integration & External Dependencies** — whether `gh search issues` can report GitHub's own partial results, or whether `github-issue-search.sh` has to call the search API directly to read them, and where the skill looks for a repository's issue template on a tracker other than GitHub. Both are how the feature is built rather than what it does, so `/speckit.plan` answers them in its research.

### Follow-on

The first answer adds a security control: a setting that lets a repository file security findings in its tracker. The maintainer approved the design on 2026-12-08, and `docs/architecture/security-findings-filing-opt-in.md` (proposed) records it with a threat model. wfctl reads the setting from the trunk's `wfctl.json` and refuses `wfctl issue create --security` unless it's on, so an agent can't turn it on by editing its branch. The contexts in `design.md` now include install-and-drift.
