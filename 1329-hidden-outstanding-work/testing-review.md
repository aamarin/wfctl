# Testing review: Keep outstanding work listed when a plan cell can't show it's finished

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 7397f3c34774cacb7540131bc4cad5136ee91079 | test plan |
| agreed-scope.md | 73faba239d26f990e4d4faa993de3dfe6205d213 | agreed scope (issue #1329) |
| issue #1331 | 756c8b234960b7bad5c5a328e0a6c80ad4388236 | issue |
| issue #1327 | c31b3572756d56fd49e428361953a83b62529c1a | issue |
| docs/architecture/plan-covers-agreed-criteria.md | f2b9345d91c6a9ed260115682db377eb21f6b391 | record |
| docs/architecture/walkthrough-evidence-goes-stale.md | 22afff2259bca34957972dfc7a2d10be7f3fd23f | record |
| wfctl/agents/skills/test-planning/references/plan-contract.md | 798ae8c51ce18cff3510f6c8d3cabff9d295c260 | plan contract |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | e05f624e40b27acf20c1dd317275265db392e72f | spec exception reason |

Every identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of a859c17ba615eba8a9b453f5914ee16f378532d5 after the refinement
- Context: fresh
- Rubric: the cross-references (checks 1 - 5, every row); Requirement and risk coverage and Expected outcomes over the obligations the sources state; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria; the reused tests C2, C3, C5, C11 - C15 and the test P4 names, opened to confirm they exist and show the outcome; the plan against `exceptions/spec.md`

## Findings

### TR-001 · BLOCKER · fixed

- About: O6, C17
- Evidence: the earlier plan's O6 expected "a case range `C5 - C9` in `Case evidence`" to read in full, and its C17 pinned that outcome, which no listed input states. test-plan.md § Obligations O6 now reads "A hyphen range in `Shows` still reads in full, written `O1-O3` or `O1 - O3`", and § Cases has no C17. No other row, failure family, or completion criterion names C17 or `Case evidence`.
- Why it matters: C17 pinned the meaning of a `Case` cell the contract doesn't allow, so a fix reading ranges only in `Shows`, which is all #1327 asks, would have failed it.
- Response: fixed by the refinement, which dropped the `Case evidence` clause from O6 and removed C17, the first option the earlier response gave. O6 now stays within `Shows`, which issue #1327 Context 2 is about.

### TR-002 · MAJOR · open

- About: P4, O8, C10
- Evidence: test-plan.md § Failure families P4 guards the two checks agreeing only on malformed forms ("C9 beside tests/test_walkthrough.py::test_an_incomplete_closing_disposition_keeps_the_walkthrough_listed"). O8 reads `withdrawn (x).`, with a trailing period, as complete (issue #1327: "a complete one prints its reason once"), while plan-contract.md says "Neither check accepts either one written another way", and the walkthrough test lists `withdrawn (merged into O2) was reverted (O5 is open again)`, text after the closing bracket, as incomplete.
- Why it matters: once O7 routes the coverage check's `withdrawn` through `closes`, `withdrawn (x).` is the one form where the trailing text decides the reading. Nothing checks that the walkthrough check reads it the way C10 does, so the two checks can disagree on exactly the form O8 is about, which is the P4 risk the plan names.
- Response: add a case, or a parameter on C5, showing a walkthrough whose obligation is `withdrawn (merged into O2).` drops off, as C10 reads it complete, and name it in the P4 row.

### TR-003 · MINOR · open

- About: O3, C4, P2
- Evidence: test-plan.md § Cases C4 covers `O1, O2` with one obligation present and closed, and the other missing or mistyped. Issue #1331's goal is "stays listed until every obligation it shows is run or closed", which also covers a case whose `Shows` names only obligations with no row.
- Why it matters: with no shown obligation found, a check that asks whether all found obligations close is asking about an empty list, which reads as true. C4 doesn't take that path.
- Response: add a parameter to C4 where `Shows` names only an ID with no row, such as `O9`, and the case stays listed.

### TR-004 · MINOR · open

- About: C8, O6
- Evidence: test-plan.md § Cases C8 is `new:` for "`O1-O3` and `O1 - O3` with O2 planned keep the walkthrough listed". tests/test_walkthrough.py::test_an_obligation_range_in_shows_keeps_an_open_obligation_open already shows `O1 - O3` with O2 planned keeping C4 listed (`.replace("| O2 | |", "| O1 - O3 | |")`, asserting `["C4 walkthrough not run"]`).
- Why it matters: the `O1 - O3` half duplicates an existing test. The refinement left C8 unchanged, and O6 now names both spellings, so the duplicate stands.
- Response: reuse the existing test for `O1 - O3`, and keep C8 new for `O1-O3` alone, or parametrize the existing test over both spellings.

### TR-005 · MINOR · open

- About: C9, O7
- Evidence: test-plan.md § Cases C9 says the malformed forms "naming AC1 are reported as covering nothing". AC1 is uncovered before the fix and after it, since a `withdrawn` obligation never covers (issue #1327: "A withdrawn obligation never counts as coverage"). What changes is the problem line: tests/test_coverage.py reports a disposition that covers nothing as "O7 has the disposition '<word>', which covers nothing".
- Why it matters: a test that asserts only that AC1 has no obligation passes before the fix, so its `Fails before: yes` failure wouldn't be about the behavior.
- Response: say in C9 that the test asserts the problem line naming the disposition as one that covers nothing.

### TR-006 · MINOR · open

- About: Policy, against exceptions/spec.md
- Evidence: exceptions/spec.md opens "No behavior change: plan-contract.md and #1278's spec ... already say ...", and test-plan.md § Policy says "The change alters behavior", with O1, O3, O5, and O7 showing outcomes that differ from today's code.
- Why it matters: the plan is right to test behavior first, but a reader comparing the two files sees a contradiction. Whether the reason is right isn't this review's question.
- Response: add a line to § Policy saying the specified behavior is unchanged and the code's behavior changes to match it, so the failing-test rule applies.

## Disagreements

- O6 cites issue #1327 Context 2, which says only that an en-dash range "still reads as its two ends". It doesn't state that a hyphen range reads in full. The reviewer reads the defect it names as the en dash differing from the hyphen form, which today's code reads in full and tests/test_walkthrough.py::test_an_obligation_range_in_shows_keeps_an_open_obligation_open already pins. So O6 guards existing behavior rather than stating a new outcome, and this is not a gap.
