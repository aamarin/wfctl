# Testing review: Make the guide's correction example completable from the evidence file

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 2e8fc6c50777858680c7b19f1dd999895314ecc8 | test plan |
| agreed-scope.md | 9679607429ea3d6e7a390a830b20fb4a333729a4 | issue #1521, as agreed |
| exceptions/spec.md | bc568268cd38619678bda0f79d2323abb7f4b40f | no-spec reason |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 | accepted record |
| history_analysis/SKILL.md | 93c6fd4cd93a42e3015c3f99994b80c3b88bcd3f | skill page the guide describes |

Every identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O8; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · MAJOR · open

- About: O1, C1, C2
- Evidence: AC1 in agreed-scope.md says the guide "says where in the evidence
  file to find it", meaning the decision's number. In test-plan.md §
  Obligations, O1 asks only that the guide "names a section of the evidence
  file that the skill page has the agent write", and in § Cases, C1 checks
  only that the section "is one the skill page lists". The skill page lists
  five sections: Scope, Coverage, Decisions, Candidates, and Saved entries.
  C2 checks the completed example against the evidence file, but not whether
  the agent found the number in the section the guide names. C5 doesn't
  compare the guide with the skill page either, although P11 says it does.
- Why it matters: a guide that sends the developer to the wrong section passes
  C1. For example, Coverage lists commit IDs with decision numbers and doesn't
  say what each decision was. C2 can pass too, since the agent holds the whole
  file and can find the number without following the guide.
- Response: have O1 and C1 require the section that lists each decision, which
  is Decisions on the skill page and "the decisions list" in agreed-scope.md.
  In C2, also record whether the number was in the section the guide names.

### TR-002 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria names the cases and the comment
  on #1521, but no checks. testing-policy.md § Rules says "Every change passes
  the five commands in `wfctl.json`'s `verify` list", which includes the
  release note check.
- Why it matters: a reader could count the plan as complete before the suite
  or the release note check passes. wfctl and CI still run both, so the gap is
  only in the plan.
- Response: add a criterion that a full `wfctl verify` passes at the final
  commit.

### TR-003 · MINOR · open

- About: O6, C6
- Evidence: test-plan.md § Obligations O6 says a file without numbers "means
  the skill page needs one more sentence", and no case or criterion covers
  that result. exceptions/spec.md says the skill page "stays as it is", and
  that is part of its "No behavior change" reason.
- Why it matters: if C6 finds an unnumbered list, the change edits a page that
  agents follow. No test in the plan would show that edit, the reason for
  skipping the spec would no longer hold, and the plan's `Inputs` row for
  `history_analysis/SKILL.md` would no longer match.
- Response: say that C6 runs before the guide changes, and that a failure
  sends the change back to `/test-planning` and the spec questions before
  anyone edits the skill page.

### TR-004 · MINOR · open

- About: C2, C3, C4, C6
- Evidence: test-plan.md § Cases relies on "every kept evidence file", "three
  evidence files from different scans", and "trial 1's kept `SKILL.md` and
  `evidence.md`". § Assumptions says they come from five scans. The plan
  doesn't identify the scans or say which two used the earlier skill page.
- Why it matters: a reader can't tell whether C6 covered all five scans, or
  whether C2's three files include one from the current skill page. A missing
  file would go unnoticed.
- Response: list the five scans with a short label each, mark the two from the
  earlier skill page, and have C6 report one result per label.

## Disagreements

- O6 accepts "a number or a label", while agreed-scope.md says the example uses
  "the decision's number". I read a label such as `D4` as a number with a
  prefix, so it isn't a gap. A label with no number in it would satisfy O6 but
  not the maintainer's decision.
