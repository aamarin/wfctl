# Testing review: Decision communication

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 3499c4232457699314e77b2206800d6a3c3982c2 | test plan |
| design.md | 8f3a7028c954f9195fd95754d014c6fbe08f57cc | design |
| spec.md | 080145f1fb1448ada66eadbbdc8fccdee561b25a | requirements |
| plan.md | c50e87a8d22cdf198f14b10c264579591326abdb | plan |
| research.md | 26c9ebef1d23c487887db4a165f140a49d31f8bd | research |
| data-model.md | c68291b2182bd34d700e5764e4e055a5594094c8 | data model |
| quickstart.md | ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b | quickstart |
| contracts/asking-inventory.md | 120545802f4b0129639241799e0cf97f7da655a6 | contract |
| contracts/narrative-coherence.md | 1a98a144bc7145fb9181b56d61d8d3a986b55233 | contract (approved guide text) |
| contracts/information-prioritization.md | 965ce34d9523afbcccc6be7f0d9a8f077c212fa3 | contract (approved guide text) |
| agreed-scope.md | fd4312b2188b0b83603c014039abf79e68a3b1c7 | agreed scope |
| docs/architecture/shared-communication-standard.md | 35cacb2d71cc4536111fe06fee2fea0bbf268320 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity matches the plan's own `Inputs` table. `testing-policy` is the only accepted record whose name starts with `testing-policy`, since `records-hold-testing-policy.md` doesn't. Earlier rounds confirmed the reused tests C10, C12, and C16, and the reviewer opened nothing else in `tests/`. The `answered:` lines under `Open clarifications` (PR-012, PR-036, PR-037, PR-038, and E1 - E3) come from the maintainer, whom each item's `Decides` names, so they count as sources and are treated as settled.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 3e9c9999cc7755c477bb3046a8fb78546c6a93af
- Context: fresh
- Rubric: every part

The maintainer authorized this round to check that the corrections verify the accepted standard and the exception ownership requirement. The reviewer read the changed rows closest: O19, O24, O25, O26, O29, O33, O35, C15, C17, C21, C23, C24, C26, C27, C29 - C36, P1, P2, and the completion criteria. Cross-references were checked row by row, and every `Cases` and `Shows` cell now resolves both ways.

The exception ownership requirement was traced from spec.md Clarifications Q2, FR-008, FR-009, FR-012, SC-002, data-model.md rule 4, plan.md item 5, and the maintainer's PR-012 answer to O4, O5, O9, O26, C5 - C7, C11, C23, and the completion criteria. Each part of the answer has a case:

1. The `#<n>` form: C5 and C11.
2. No silently added exception: C6 and C7.
3. A valid, open owning issue: C23.
4. A visible and traceable handover: C23, C30, and C31.
5. The explicit human review obligation: C23 and its completion criterion.

The accepted record's required items, shipped defaults, never-remove rule, README consequence, and no-new-approval consequence map to C13, C14, C17, C20, C26, C32, C36, and O19.

## Findings

### TR-001 · MAJOR · fixed

- About: O6, C3, C9 (US2 scenarios 8 and 9)
- Evidence: test-plan.md § Cases had no case comparing an entry's `asks` with `origin/main`'s inventory.
- Why it matters: a branch could flip a compliant skill to `asks = false` and drop its link.
- Response: fixed by O24 and C21.

### TR-002 · MAJOR · fixed

- About: FR-013
- Evidence: test-plan.md § Obligations had no obligation for FR-013.
- Why it matters: a link added to a vendored `SKILL.md` would pass and be reverted upstream.
- Response: fixed by O25 and C22, and the narrower gap TR-013 is fixed too.

### TR-003 · MAJOR · fixed

- About: O9, C11 (FR-012, SC-002)
- Evidence: test-plan.md § Obligations O9 stated an ownership outcome C11 didn't show.
- Why it matters: C11 could pass with an exception on an unowned skill.
- Response: fixed. O9 states only the `#<n>` form, and O26 with C23 checks ownership.

### TR-004 · MAJOR · fixed

- About: Policy, Completion criteria
- Evidence: test-plan.md § Cases had no case exercising the changed guide after `install-skills`.
- Why it matters: testing-policy.md requires exercising a change under `wfctl/agents/`.
- Response: fixed by O27, C24, and its completion criterion.

### TR-005 · MINOR · fixed

- About: C17, P1, O19
- Evidence: test-plan.md § Cases C17 now checks for "exactly one paragraph" and bans only "customiz" and "override", leaving a promise of identical output to C15's read. P1 names C13, C14, C17, C26, C31, and C32. O19 cites C15 and C20 beside C19.
- Response: fixed by the C17, P1, and O19 edits.

### TR-006 · MAJOR · fixed

- About: O11, C13 (FR-003)
- Evidence: round 2 found C13 didn't check the never-remove statement or the clarity rule.
- Response: fixed in round 3.

### TR-007 · MAJOR · fixed

- About: O29, C26 (FR-017)
- Evidence: round 2 found C26 named no text for "the organization section doesn't repeat".
- Response: fixed in round 3.

### TR-008 · MINOR · fixed

- About: C26, C32
- Evidence: test-plan.md § Cases C26 now compares "from the `Make the explanation hold together` heading through the line before the contract's second `---`", and C26 and C32 both say "The heading's level may change ... and its words may not".
- Response: fixed.

### TR-009 · MAJOR · fixed

- About: O30, C27 (FR-018, SC-006)
- Response: fixed in round 3.

### TR-010 · MAJOR · fixed

- About: O27, O30, C24 (US3 scenario 6)
- Response: fixed in round 3.

### TR-011 · MAJOR · fixed

- About: O34, C31 (FR-020)
- Response: fixed in round 3, and the narrower gap TR-020 is fixed too.

### TR-012 · MAJOR · fixed

- About: O32, C31 (FR-019)
- Response: fixed in round 3.

### TR-013 · MINOR · fixed

- About: O25, C22 (FR-013)
- Evidence: test-plan.md § Cases C35 runs `git diff origin/main --stat` over the 13 upstream-derived skill folders and expects no change, and O25 now lists C35.
- Response: fixed.

### TR-014 · MINOR · fixed

- About: Policy, Completion criteria
- Evidence: test-plan.md § Completion criteria now requires a full `wfctl verify` at the head and names the six required checks.
- Response: fixed.

### TR-015 · MINOR · fixed

- About: C30, P2
- Evidence: test-plan.md § Cases C30 now requires a non-zero exit naming the file when the inventory is missing or can't be parsed, and P2 lists C30.
- Response: fixed.

### TR-016 · MINOR · fixed

- About: O32, C30
- Evidence: test-plan.md § Cases C30 cites `data-model.md § State changes` as the source of `pending owner`.
- Response: fixed.

### TR-017 · MINOR · fixed

- About: O30, C27, C33 (FR-018, FR-022)
- Evidence: test-plan.md § Cases C27 records `git -C <spec store> diff --stat` over #1267's `evaluation/` folder before and after grading, and C33 applies "the same limits on #1267's material as C27".
- Response: fixed.

### TR-018 · MINOR · fixed

- About: O36, C24
- Evidence: test-plan.md § Cases C24's `Shows` cell now reads "O27, O30, O31, O36".
- Response: fixed.

### TR-019 · MINOR · fixed

- About: O29, O35, C26, C32
- Evidence: test-plan.md § Cases C36 reads the organization and detail sections for a reworded restatement, and C26 and C32 say their phrase checks "catch verbatim copies only".
- Response: fixed.

### TR-020 · MINOR · fixed

- About: O34, C31
- Evidence: test-plan.md § Cases C31 now allows "an optional colon" and the `<owner>/<repo>#1181` form.
- Response: fixed.

### TR-021 · MINOR · fixed

- About: O37, C34
- Evidence: test-plan.md § Cases C34 names a seeded variant that is expected to fail: the first C24 sample reply with its remaining-risk sentence removed.
- Response: fixed.

### TR-022 · MINOR · fixed

- About: C24
- Evidence: test-plan.md § Cases C24 grades in "a fresh-context subagent that sees only the reply and the rubric". Without one, it records the self-grade as an evidence limit that doesn't count as a pass.
- Response: fixed.

### TR-023 · MINOR · open

- About: O5, C6, O26 (FR-009, the PR-012 handover)
- Evidence: test-plan.md § Cases C6 says "an exception absent from the `main` inventory text fails, and one present passes". data-model.md rule 4 says "The rule compares the key, not the issue, so a branch can change the issue an exception names", and plan.md item 5 makes that the handover mechanism the maintainer approved under PR-012.
- Why it matters: C6 doesn't pin which side of that rule a handover falls on. A check that compares the key and the issue together would pass C6 and reject every approved handover. Neither direction lets an unowned exception through, since C23 still reads each issue.
- Response: add to C6 that an exception with the same key and a changed issue passes, and one with a new key fails.

### TR-024 · MINOR · open

- About: P6, C6, C7 (FR-009, the spec.md edge case "If `main` has no inventory yet")
- Evidence: test-plan.md § Failure families P6 reads "no: the check has no fallback". plan.md says "When `origin/main` is readable and holds no inventory ... the ratchet has nothing to compare", and data-model.md rule 4 applies "unless `main` has no inventory". That is a fallback that accepts every exception. C7 covers only an unreadable `origin/main`, and no case shows a readable `main` with no inventory file.
- Why it matters: only C11 on this branch exercises the accept-all path, and only implicitly. Once this merges, `main` holds an inventory, so the risk is small, but the P6 row misstates the design.
- Response: correct P6 to name the first-baseline path, and point it at a case showing that only an absent file at a readable `main` takes it, such as C9's fake bundle with no `main` inventory, which plan.md already describes.

## Disagreements

- O20, O21, and O22 name `E1`, `E2`, and `E3` in their `Cases` cells rather than a case. The reviewer reads these as references to the escalations, which an `escalated` obligation carries.
- The accepted record's Consequences say the standard "is evaluated without the personal skill first, then with it, and each run records which instructions were active". No spec requirement states it, and the record leaves reply checking to #1267. The reviewer treats it as settled scope outside the test plan's sources and raises no finding. C18 and C24 record the guide revision but not which personal skill was active. A reader who wants that recorded would add it to C24 at PR review.
- C27's `git diff --stat` shows only uncommitted changes, so a committed edit to #1267's folder wouldn't appear. The spec store is committed by `wfctl store specs`, not during grading, so the reviewer reads the check as adequate and raises no finding.
- TR-023 and TR-024 aren't material. Neither lets the accepted standard or the exception ownership requirement ship unverified: C23 and its completion criterion verify each owning issue regardless, and C6 and C7 keep the guard against a silently added exception.
