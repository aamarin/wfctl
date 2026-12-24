# Testing review: Delete the test that reads a deleted release note

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 93c47e72ffe1c401efbc598d993eb0bcd568f324 | test plan |
| agreed-scope.md | 322365cc330b2b4b7d15acbf658906a9852a3df7 | requirements |
| issue #1386 | 322365cc330b2b4b7d15acbf658906a9852a3df7 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | 533659b5f4ea6bf95167992a4edf592f138ec975 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: exemption claim
- Review type: first
- Context: fresh
- Rubric: Check 5 of the cross-references, then Exemption claims

## Findings

### TR-001 · MAJOR · open

- About: Policy, the conditions of the exemption claim
- Evidence: test-plan.md § Completion criteria names one place for the claim, "The PR body's section on validation states the claim", and § Policy names none. testing-policy.md § Exemptions says "The agent classifies the change and states the claim in the commit message and in the section of the PR body that reports validation or testing."
- Why it matters: the change could be committed and merged by following the plan without the claim in the commit message, which the policy requires of every exempt change.
- Response: add to the completion criteria that the commit message states the claim.

The claim meets the rubric's four conditions otherwise. The plan edits one
test file and adds a release note. The policy's list of kinds ("Examples are")
doesn't name a test file and doesn't close the list, and a test function in
`tests/` has no runtime or agent-facing effect. Nothing under
`wfctl/agents/` changes, the plan lists the checks that still run, and the
two files cover what the issue asks to change. The reason in
`exceptions/spec.md` doesn't contradict either obligation. The code review
group and the maintainer still confirm the claim at the PR.

## Disagreements

None.
