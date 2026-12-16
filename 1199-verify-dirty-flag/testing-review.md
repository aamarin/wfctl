# Testing review: Measure ignores a verify run on uncommitted changes

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 89fc1b1d8290521f9988754d2386e12e6b8b9947 | test plan |
| issue #1199 | 94f8445802a1d232e20eb67b4e8166b4b7af5cbe | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/wfctl-runs-the-verification.md | 737e16e5908bbf17a961af5a8099e731a9707f8e | record |
| exceptions/spec.md | f321c74380373431927051952a490fe84133ba48 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O6; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · MINOR · open

- About: C5
- Evidence: test-plan.md § Cases C5 adds `dirty` false to "its event", in the
  singular. That test is parametrized over several verify events, and the
  failed, light, and before-the-commit events expect `unverified`. Under
  test-plan.md § Obligations O3, an event with no flag reads `unverified` too.
- Why it matters: if only the passing event gets the flag, the other three
  pass because the flag is missing. They would no longer show that the exit
  code, the kind, or the time is checked.
- Response: say in C5 that every verify event in the test carries `dirty`
  false, and that the same holds for any other existing test that expects
  `unverified` for another reason.

### TR-002 · MINOR · open

- About: Completion criteria, O6
- Evidence: test-plan.md § Completion criteria lists the cases and E1 only.
  O6 requires the failing tests "in their own commit", and testing-policy.md
  § Rules requires the five commands in the `verify` list to pass.
- Why it matters: a reader can check every criterion and still not know
  whether the failing tests were committed before the fix or the checks ran.
- Response: add one criterion for the commit order and one for a passing
  `wfctl verify` on committed code.

## Disagreements

- E1 says the other answer changes one function and C3's expected value. This
  review reads C7 as unaffected by that answer. The issue's Goal counts a
  verify "only when the verify ran on committed code", and a value that isn't
  a boolean doesn't show that. The Goal therefore supports C7 without E1.
- O4 asks for the flag at the start of the run, and C2's trees don't change
  during it, so C2 can't tell the start from the end. This isn't a gap for
  measure, since a run whose flag changes is already `inconclusive`.
