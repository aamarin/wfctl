# Research: Boundary guidance in architecture-design

The spec had no open unknowns. These are the choices the plan settles.

## R1. Where each passage goes

- Decision: step 3's passage follows the paragraph that asks whether a known solution fits. Step 5's passage follows the paragraph on fitness functions.
- Rationale: the agent picks its approaches right after the known-solution check, and names the decision's check in the fitness-function paragraph. `docs/architecture/design/1219-boundary-guidance-in-steps.md` decides that the guidance goes in these two steps.
- Alternatives considered: a new reference file, and an edit to `clean-code`. The record gives the reason for each.

## R2. What the tests read

- Decision: each test takes the new passage from one step, joins its wrapped lines, and looks for key terms in it.
- Rationale: a match on the whole file or step could pass on text that was already there, and a match on exact sentences would fail on a harmless rewording.
- Alternatives considered: a snapshot of the passage. It fails on every edit and doesn't say which rule was lost.

## R3. How to confirm nothing else was added

- Decision: a review of `git diff main...HEAD` confirms that the change adds no skill, pipeline step, gate, or required output (C11).
- Rationale: that describes this branch, not the product. A permanent test for it would block a later change that adds a skill for a good reason.
- Alternatives considered: the test that #1219's second criterion asks for. The PR body says the diff review replaces it.

## R4. What to do when a walkthrough misses

- Decision: find the wording that misled the agent, fix the text, reinstall, and rerun all three cases with fresh agents. After two fixes with a case still missing, stop and ask the maintainer.
- Rationale: a fix for one case can break another, so all three run again. The case's wording and expected answer stay the same, since changing them would hide the miss.
- Alternatives considered: rerunning only the missed case, and rerunning without a fix until it passes. Neither shows that the text works for all three cases.
