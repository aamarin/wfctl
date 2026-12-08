This report is illustrative. It reviews a copy of the test-planning skill's
`examples/localized-bug.md` with its regression case C1 removed, which is the
gap a fresh reviewer should find. The planned part and `exceptions/spec.md`
identities are made up for the example, and a real report writes the full id
the command prints.

# Testing review: Shell-quote the key in the session report's pointer line

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 5c0e1f4a8b2d9e7c3f6a1b0d4e8c2f7a9b3d5e1c | test plan |
| issue #699 | b78f273cfc98e5bd8499b3f82a830e4bcc833781 | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| exceptions/spec.md | 9d41a7c2e8f05b3d6a1c9e4f7b2d8a0c5e3f1b6d | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O3; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · BLOCKER · open

- About: O1, O3, P1
- Evidence: test-plan.md § Obligations O1 and O3 name C1 as their case,
  test-plan.md § Failure families gives P1 the case C1, and test-plan.md §
  Cases has no C1. The review on PR #712 is O1's source, and
  testing-policy.md § Rules says a bug fix commits a failing test that
  reproduces the bug.
- Why it matters: nothing in the plan reproduces the bug, so the fix could
  ship with no test that fails before it, which the policy rules out. The bug
  is a text check that misses one form of the key, so P1 is the family this
  change most needs a case for.
- Response: add a case that passes a key a shell would expand, such as
  `$(touch$IFS/tmp/pwn)`, marked `yes` under `Fails before`.

## Disagreements

None.

---

The plan's `Assessment` after this review:

```markdown
## Assessment

Verdict: gaps

- TR-001 (BLOCKER) No case reproduces the bug O1, O3, and P1 name.

Reviewed: test-plan.md (planned part) 5c0e1f4a8b2d9e7c3f6a1b0d4e8c2f7a9b3d5e1c on 2026-12-06T14:02Z
```

On the no-spec route, step 4 of the design passes sends TR-001 back to
`/test-planning` once. A reassessment that finds C1 restored marks the
finding `fixed`, and the change goes on to the failing test.
