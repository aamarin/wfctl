# Research: test implementation methodology

## R1. Where the guidance lives

Decision: test craft in `clean-code/references/tests.md`, and the plan-bound workflow in `test-planning/references/implementing-the-plan.md`, which the implement wrapper and design passes step 4 both point at.
Rationale and alternatives: `docs/architecture/design/872-test-guidance-split-by-reason-to-change.md`.

## R2. Where the evidence lives

Decision: a new `Implementation` section in `test-plan.md`, written only by the implementing agent.
Rationale and alternatives: `docs/architecture/implementation-evidence-in-test-plan.md`.

## R3. What counts as a failure for the right reason

Decision: the recorded failure is an assertion failure whose message is about the behavior the case shows. A failure from a missing import, an undefined name, a syntax error, or a broken fixture doesn't count. When the code under test doesn't exist yet, the agent adds the smallest stub that exists and returns a wrong result, then reruns.
Rationale: #947's code review found a test and its code in one commit, and splitting it would have produced a failure on a missing module, which shows the module was missing and nothing about the behavior. Beck's red step expects the test to fail for the expected reason; that passage wasn't checked from here (see R6).
Alternatives considered: any non-zero exit before the fix. We didn't choose it because it accepts the #947 case.

## R4. Coverage gap analysis

Decision: run the repository's coverage tool on the tests the change touches, read the decisions in the lines the branch adds or changes, branch coverage where available. Each uncovered decision gets a supplemental case, a reason it needs none, or an escalation. No percentage. The command comes from the repository's instructions or testing policy.
For wfctl: `uv run pytest --cov=wfctl --cov-branch --cov-report=term-missing <tests>` and compare the missing lines against `git diff -U0 $(git merge-base origin/main HEAD)`. This goes in `AGENTS.md`'s testing conventions, since it's wfctl-specific (`knowledge-placement.md`).
Alternatives considered: a diff-coverage tool such as `diff-cover`. We didn't choose it because it adds a dependency and a threshold-shaped report for a step that only needs the list of uncovered lines.

## R5. Reused and changed tests

Decision: a reused test runs unchanged. If the change has to edit its expectation, the row records it as changed and names the obligation stating the new value; with no such obligation, the agent escalates.
Rationale: editing an existing expectation to match new code is the one move that makes a test agree with the code by construction. `clean-code/references/after-implementation.md` already says a refactor never changes an expected output.

## R6. Source verification

Checked by fetching each page on 2026-12-04.

| Source | Result | What it supports |
| --- | --- | --- |
| *Software Engineering at Google*, ch. 11 "Testing Overview" (Adam Bender), abseil.io | Loaded; the page shows no edition or year | Test size and scope are two separate dimensions; the 80/15/5 mix of unit, integration, and end-to-end tests; coverage "is not a substitute for thinking critically about how well your system is tested" |
| Same, ch. 12 "Unit Testing" (Erik Kuefler) | Loaded | Test through public APIs "in the same way its users would"; "write a test for each behavior" rather than each method; interaction tests are more brittle than state tests |
| Same, ch. 13 "Test Doubles" (Andrew Trenk, Dillon Bly) | Loaded | "A real implementation is preferred if it is fast, deterministic, and has simple dependencies"; a fake is preferred over other doubles; interaction testing "should be avoided when possible". The page doesn't say interaction testing is right when the interaction is the contract, so that rule is ours, from the #872 working agreement |
| Same, ch. 14 "Larger Testing" (Joseph Graves) | Loaded | "The primary reason larger tests exist is to address fidelity"; "Unit tests alone cannot verify this compatibility" |
| "Testing on the Toilet: Test Behaviors, Not Methods", Google Testing Blog, 2014-04-14 | Title and date loaded; the body didn't come through | Not cited for its text. Ch. 12 carries the same rule and was checked |
| Gherkin reference, cucumber.io | Loaded | Given, When, Then steps for context, action, and outcome |
| Khorikov, *Unit Testing Principles, Practices, and Patterns*, Manning, January 2020 | Year and publisher checked; the table of contents isn't on the page | Cited by title and year only. Chapter numbers aren't checked from here |
| Myers, Sandler, Badgett, *The Art of Software Testing*, 3rd ed., Wiley | The publisher page refused the fetch | Cited by title and edition only, marked unverified |
| Crispin and Gregory, *Agile Testing* (2009) | Not fetched | Cited by title only, marked unverified |
| Beck, *Test-Driven Development: By Example* | Not fetched | Cited by title only, marked unverified |

#623 records that the maintainer inspected the cited chapters of the four books. The source map repeats that and says which claims rest on it.
