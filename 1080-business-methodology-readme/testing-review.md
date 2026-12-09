# Testing review: Explain wfctl's business-driven engineering method in the README

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 086ee43e70557106d9a51a7bacc0553305e38809 | test plan |
| issue #1080 | a42c0ad8d52023f15a9cf3df972ada8b5bbd96df | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| exceptions/spec.md | 53f38d89fa8f9c85e19a3b39b104ec2bf2beae5a | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: exemption claim
- Review type: first
- Context: fresh
- Rubric: Check 5 of the cross-references, then Exemption claims

## Findings

### TR-001 · MINOR · open

- About: Policy, Assumptions
- Evidence: test-plan.md § Policy lists the edited files as `README.md`,
  `docs/architecture/domain/vision.md`, "one SVG under `docs/drawings/`", and a
  release note, and § Assumptions says "A file outside those voids the claim."
  Issue #1080 § Visualization says "Use separate drawings if combining these
  concepts makes the diagram difficult to read. The existing lifecycle and
  evidence-loop drawings may be retained or updated rather than duplicated."
  `docs/drawings/` already holds `readme-lifecycle.svg`,
  `readme-evidence-loop.svg`, and `readme-pipeline.svg`.
- Why it matters: the issue allows several new SVGs or an edit to an existing
  one. Either is the same kind of file the policy's exemption names, but the
  plan's wording ("one new SVG") would read as voided the first time the
  change does it, and a reader at the PR could take the claim as outside its
  own conditions (Exemption claims, check 4).
- Response: write the SVG scope as "one or more SVGs under `docs/drawings/`,
  new or edited", in Policy and Assumptions, and in the Completion criteria's
  render check.

## Disagreements

None. The claim meets all four exemption conditions: every listed file is a
kind the policy's Exemptions section names (`README.md`, `docs/`, a release
note), none is under `wfctl/agents/`, the plan says which checks still run, and
the list covers the files the issue's Scope asks to edit. P3's reason holds:
no test in `tests/` reads the real `README.md` or `docs/drawings/` (the matches
are scratch repositories), and neither architecture view's `covers` line names
either file. The code review group and the maintainer still confirm the claim
at the PR.
