# Testing review: Decision communication

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 3e9c9999cc7755c477bb3046a8fb78546c6a93af | test plan |
| design.md | 278b1744b7509da23cba1e2bf06647ac745f6dd6 | design |
| spec.md | 42b1c7dcfd38426982a9ca1645cb5ed0f3d387a7 | requirements |
| plan.md | 56489c0d8b781ce7862f97d7332e4039060c4e4d | plan |
| research.md | 97c65020b63db974c416cdad094253f95d225594 | research |
| data-model.md | 5771f74fd09a664301d889bcf850aa04809f857c | data model |
| quickstart.md | ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b | quickstart |
| contracts/asking-inventory.md | 495bfae0908baac2b467b55b250bec3d20585294 | contract |
| contracts/narrative-coherence.md | e34ac5494f0dcd22a82cd31464cacf7d0519d4cb | contract (approved guide text) |
| contracts/information-prioritization.md | 36ebbf9237b221164f83b62737003ce8324add5b | contract (approved guide text) |
| agreed-scope.md | fd4312b2188b0b83603c014039abf79e68a3b1c7 | agreed scope |
| docs/architecture/shared-communication-standard.md | 35cacb2d71cc4536111fe06fee2fea0bbf268320 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity matches the plan's own `Inputs` table. `testing-policy` is the only accepted record whose name starts with `testing-policy`. The three reused tests exist in `tests/test_asking_rules.py`, as round 2 confirmed, and the reviewer read nothing else in that file. The `answered:` lines E1 - E3 under `Open clarifications` come from the maintainer, whom each escalation's `Decides` names, so they count as sources.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 5a01189a1886d744cd96c7e0a9e9bbca5f85e938
- Context: fresh
- Rubric: every part

The cross-references were checked row by row. Every `Cases` cell and `Shows` cell resolves, every case the failure families and completion criteria name exists, and the first `## Assessment` line follows the whole of `Completion criteria`. One reference runs one way only (TR-018). Since round 2 the plan gained O35 - O37 and C32 - C34, renumbered O29 and C26 to "second section", and rewrote C13, C24, C26, C27, C31, and the contract's section order. Those rows got the closest read.

## Findings

### TR-001 · MAJOR · fixed

- About: O6, C3, C9 (US2 scenarios 8 and 9)
- Evidence: test-plan.md § Cases had no case comparing an entry's `asks` with `origin/main`'s inventory.
- Why it matters: a branch could flip a compliant skill to `asks = false` and drop its link.
- Response: fixed by O24 and C21, which fail a flip from `true` to `false` while the file still holds a backstop phrase or a link, and a new `asks = false` entry whose file holds a backstop phrase (plan.md § Changes after the first plan review item 1).

### TR-002 · MAJOR · fixed

- About: FR-013
- Evidence: test-plan.md § Obligations had no obligation for "No Spec Kit-derived or other upstream file MUST be edited."
- Why it matters: a link added to a vendored `SKILL.md` would pass and be reverted by the next upstream pull.
- Response: fixed by O25 and C22. The narrower gap left is TR-013.

### TR-003 · MAJOR · fixed

- About: O9, C11 (FR-012, SC-002)
- Evidence: test-plan.md § Obligations O9 stated an ownership outcome that C11 didn't show.
- Why it matters: C11 could pass with an exception on an unowned skill.
- Response: fixed. O9 states only the `#<n>` form C11 shows, and O26 with walkthrough C23 checks each exception's issue against its owner.

### TR-004 · MAJOR · fixed

- About: Policy, Completion criteria
- Evidence: test-plan.md § Cases had no case exercising the changed guide after `install-skills`.
- Why it matters: testing-policy.md requires the author to "exercise what changed" for any edit under `wfctl/agents/`.
- Response: fixed by O27 and C24, and the completion criterion "C24 ran after the last change under `wfctl/agents/`." The narrower gap left is TR-014.

### TR-005 · MINOR · open

- About: C17, P1, O19
- Evidence: test-plan.md § Cases C17 still fails on "customiz", "override", "identical", though FR-014 permits a paragraph that says it promises no identical output, and C17 doesn't check SC-005's "one paragraph". § Failure families P1 still names only C9 and C10, though C13, C14, C17, C26, C31, and C32 are text checks too. O19's case C19 is still "the full test suite ... passes unchanged". (C13 and C14 now pin what they check, so the P1 row is the part left.)
- Why it matters: C17 can reject a correct paragraph and pass a two-paragraph one, and C19 can't show that the new guide text leaves the approval rules alone.
- Response: let C17 count paragraphs and ban only advertising a control. Add the text checks to P1 and name what each pins. Say in O19 that FR-015 rests on the existing tests plus the C20 and C15 reads.

### TR-006 · MAJOR · fixed

- About: O11, C13 (FR-003)
- Evidence: round 2 found C13 didn't check the "never remove required information" statement or the clarity rule.
- Why it matters: the guide could drop the clarity rule or reword it unnoticed.
- Response: fixed. C13 now checks the statement, the organization and detail sections, and a clarity section matching plan.md § Guide source text word for word, and C26 and C32 pin the first two sections.

### TR-007 · MAJOR · fixed

- About: O29, C26 (FR-017)
- Evidence: round 2 found C26 named no text for "the organization section doesn't repeat".
- Why it matters: an unnamed check can't fail.
- Response: fixed. C26 now fails when any other section contains "immediate orientation", "original objective", "business objective when", or "what we are trying to accomplish". The narrower gap left, a paraphrase, is TR-019.

### TR-008 · MINOR · open

- About: C26, C32
- Evidence: test-plan.md § Cases C32 gives the compared span, "from its `## Decide what deserves the user's attention` heading through its closing sentence". C26 still says only "the approved section from `contracts/narrative-coherence.md` word for word", and the contract holds a preamble, the section under `## Make the explanation hold together`, and a `## Failure case`. Neither case says whether the heading level may change when the section nests under a defaults heading.
- Why it matters: a test comparing the wrong span could demand the Failure case, or fail a correct copy that nests the heading one level lower.
- Response: say in C26 that the compared text runs from the `Make the explanation hold together` heading to the line before the second `---`, and in C26 and C32 whether the heading level may change.

### TR-009 · MAJOR · fixed

- About: O30, C27 (FR-018, SC-006)
- Evidence: round 2 found C27 named no reply known to fail and gave no pass rule or revision.
- Why it matters: with no known failure the failing branch of O30 never runs.
- Response: fixed. C27 names Reply 02 as the known failure, expects a fail on the purpose question and the six questions, states the pass rule, records the revision per row, and grades Reply 02 only under this delivery's rubric. SC-006 now states Reply 02 as a failure case, so no source is missing.

### TR-010 · MAJOR · fixed

- About: O27, O30, C24 (US3 scenario 6)
- Evidence: round 2 found no case graded a reply written by following the new guide.
- Why it matters: the plan showed the grading worked, not that the guide produced coherent replies.
- Response: fixed. C24 now writes two sample replies by following the installed guide and grades them with C27, C33, and C28. The narrower gap left is TR-022.

### TR-011 · MAJOR · fixed

- About: O34, C31 (FR-020)
- Evidence: round 2 found C31 checked three closing keywords in the body only and left AC8 off its open list.
- Why it matters: a `closes #1181` body or a `Fixes #1181` commit would close the issue on merge.
- Response: fixed. C31 now searches the body and every commit message for all nine keywords, case-insensitively, replaces the template's seeded `Closes #` line, and lists AC8. The narrower gap left is TR-020.

### TR-012 · MAJOR · fixed

- About: O32, C31 (FR-019)
- Evidence: round 2 found nothing checked that the PR body carries the table.
- Why it matters: the script and its test could pass while the maintainer never sees the table.
- Response: fixed. C31 runs `.github/scripts/asking_exceptions.py` at the PR's head and checks the body carries it row for row, and O32 states the outcome.

### TR-013 · MINOR · open

- About: O25, C22 (FR-013)
- Evidence: test-plan.md § Cases C22 fails "a link added to an upstream-derived `SKILL.md`". FR-013 forbids any edit to an upstream file.
- Why it matters: an edit that isn't a link passes C22 and is reverted by the next upstream pull.
- Response: add to C15 or C23 a walkthrough reading of `git diff origin/main` over the upstream-derived skills, expecting no change.

### TR-014 · MINOR · open

- About: Policy, Completion criteria
- Evidence: test-plan.md § Policy says "The five `wfctl verify` commands and the six required checks still run". § Completion criteria names none of them.
- Why it matters: the plan could be called done with ruff, mypy, the release note check, or the import check unrun, since C19 is the test suite alone.
- Response: add a completion criterion for a full `wfctl verify` pass at the head and the six required checks.

### TR-015 · MINOR · open

- About: C30, P2
- Evidence: test-plan.md § Failure families P2 names only C7. C30 tests the table from a real and a fake inventory, never an unreadable one.
- Why it matters: a script that prints an empty table when the inventory is missing or fails to parse tells the maintainer that adoption is complete.
- Response: add to C30 that a missing or malformed inventory makes the script fail, and list C30 under P2.

### TR-016 · MINOR · open

- About: O32, C30 (FR-019)
- Evidence: test-plan.md § Cases C30 expects "an adoption status of `pending owner`". No source names that value. data-model.md § State changes gives an exception one state while it's present.
- Why it matters: the test pins a string no source gives.
- Response: cite data-model.md § State changes as the source of the value in C30.

### TR-017 · MINOR · open

- About: O30, C27, C33 (FR-018, FR-022)
- Evidence: spec.md FR-018 says "Grading MUST NOT change #1267's replies, criteria, answer keys, or observations", and FR-022 applies the same limits. test-plan.md § Cases C27 says they "stay unchanged" and C33 refers back to C27. No case checks it.
- Why it matters: an edit to #1267's frozen material during grading would go unnoticed.
- Response: add to C27 a diff of #1267's evaluation folder before and after grading, expecting none.

### TR-018 · MINOR · open

- About: O36, C24
- Evidence: test-plan.md § Obligations O36 lists "C33, C24" in its `Cases` cell. § Cases C24's `Shows` cell reads "O27, O30, O31" and C24 grades its first sample with C33's rubric.
- Why it matters: the reference runs one way, so a reader following C24 doesn't learn it carries part of O36.
- Response: add O36 to C24's `Shows` cell.

### TR-019 · MINOR · open

- About: O29, O35, C26, C32 (FR-017, FR-021)
- Evidence: test-plan.md § Cases C26 fails on four opening phrases, and C32 on "keep to the decision at hand" and "narrate", in sections other than their own. FR-021 forbids the organization section to carry "the rule against narrating routine activity", and FR-017 forbids it to repeat the overview, objective check, and business-objective rule.
- Why it matters: the organization section is condensed from the maintainer's text, so a reworded copy such as "leave out updates on routine activity" passes every phrase check while repeating the rule.
- Response: add to C15 or C20 a walkthrough read of the organization section against the three coherence parts and the narration rule, and say in C26 and C32 that the phrase checks catch verbatim copies only.

### TR-020 · MINOR · open

- About: O34, C31 (FR-020)
- Evidence: test-plan.md § Cases C31 searches for a closing keyword "followed by #1181 or the issue's URL". GitHub also links the forms `closes: #1181` and `closes <owner>/<repo>#1181`.
- Why it matters: a commit message such as `Fixes: #1181` passes the search and closes the issue on merge, which FR-020 and the maintainer's E2 answer forbid.
- Response: widen C31's pattern to an optional colon and the `<owner>/<repo>#1181` form.

### TR-021 · MINOR · open

- About: O37, C34 (FR-022, FR-001)
- Evidence: test-plan.md § Cases C34 checks "each reply that passes C33" against the always-visible list and fails one that left out a risk, cost, uncertainty, or approval consequence. It names no reply, or seeded variant, expected to fail.
- Why it matters: if every reply that passes C33 happens to keep its required items, C34 passes and the failing branch of O37 never runs, so it shows nothing about ranking dropping a required item.
- Response: name in C34 a reply known to drop a required item, or a variant of a passing reply with one item removed, and expect the fail.

### TR-022 · MINOR · open

- About: O30, O31, O36, C24
- Evidence: test-plan.md § Cases C24 has the implementing agent write both sample replies and grade them with C27, C33, and C28. C27's pass rule is that "the grader answers every question from the reply alone".
- Why it matters: the author of a reply knows its context, so a self-grade can't test "from the reply alone", and two samples written by their own grader show little about replies in general.
- Response: have C24's grading done in a fresh context that sees only the reply, or record the self-grade as an evidence limit in `evaluation/grading.md`.

## Disagreements

- O20, O21, and O22 name `E1`, `E2`, and `E3` in their `Cases` cells rather than a case. The reviewer reads these as references to the escalations, which an `escalated` obligation carries.
- spec.md's Session 2026-12-21 clarification says the accepted record "already lists" information prioritization and narrative coherence as shipped defaults. The record names "organization, progressive disclosure ... and clarity". The reviewer reads the two new defaults as parts of organization and disclosure, as the clarification does, and raises no finding. C20 reads the record against the agreed criterion only, so a reader who disagrees would decide it at the PR review.
- On TR-016, a constant status column may carry less than the maintainer meant by "adoption status". The data model supports the constant, so the reviewer reports only the missing citation.
