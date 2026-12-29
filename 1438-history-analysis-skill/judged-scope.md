Scan Git repositories and generate a personal coding profile

## Goal under #1302

Give a developer a reusable, private SKILL.md that helps coding agents write software the developer can understand, debug and maintain. Capture how the developer approaches problems as well as naming and style.

## What the skill does

1. Take the repositories the developer authorizes and their identity information. Read Git history directly, read-only. No prepared evidence folder is required. Consider the full available history within that authorization, including collaborative projects and recent work. Report gaps in coverage.
2. Identify the developer's own choices using #1371. Use changes, tests and available explanations to find recurring preferences about naming, domain concepts, structure, complexity and trade-offs. Distinguish patterns from inferred reasons.
3. Present concise candidates with supporting decisions, counterexamples and scope. Let the developer confirm, narrow, reject or defer them and say whether an old preference still applies.
4. Generate a private personal coding profile as SKILL.md from confirmed guidance. Explain when each preference applies, what to do and any exceptions. Keep evidence separate from reusable instructions.

## Acceptance criteria

- [ ] From a clean session, scan synthetic Git repositories directly and produce the profile without manual extraction. Demonstrate how to invoke the skill.
- [ ] In a mixed-author repository spanning 2022 and later years, find the developer's decisions across the history. Exclude others' decisions, ambiguous attribution, duplicates and agent suggestions accepted without independent reasoning.
- [ ] Trace each proposed pattern to real alternatives in the example history. Show a naming choice and an engineering trade-off. Explain contrary evidence and avoid inventing motives.
- [ ] Only confirmed, current guidance appears in the final profile. Rejected, deferred or contradictory choices do not count. With insufficient evidence, say so and invent no rules.
- [ ] Show a coding agent applying a confirmed rule on a fresh example and leaving it out when it does not apply. The profile contains no raw history or private identifiers.

Use synthetic repositories for development. #1305 owns the separately approved real run. Extra infrastructure is tracked only in #1461 and does not block this skill. This scope supersedes the prepared-folder requirement.
