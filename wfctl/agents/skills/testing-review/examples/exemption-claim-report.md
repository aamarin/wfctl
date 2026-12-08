This report is illustrative. It reviews the test-planning skill's
`examples/non-behavioral-edit.md`, which claims the testing policy's
exemption for a README edit. The planned part and `exceptions/spec.md`
identities are made up for the example, and a real report writes the full id
the command prints.

# Testing review: Say in the README that wfctl reviews each change and checks boundaries

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | a8c2d4e1f7b3096c5d2a8e4b1f7c3d9a6e0b2f58 | test plan |
| issue #735 | ed23cdf9fbbfdea983706f27445cda5480302399 | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| exceptions/spec.md | 4e7b90d3a6c1f8e2b5d0a7c4e9f1b3d6a8c2e507 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: exemption claim
- Review type: first
- Context: fresh
- Rubric: Check 5 of the cross-references, then Exemption claims

## Findings

No finding. Every rubric part the scope lists ran.

The claim names `README.md`, `docs/reference.md`, and a release note, which are
kinds of file the policy's exemption names, and nothing under `wfctl/agents/`.
The plan lists the checks that still run. The code review group and the
maintainer still confirm the claim at the PR.

## Disagreements

None.

---

The plan's `Assessment` after this review:

```markdown
## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) a8c2d4e1f7b3096c5d2a8e4b1f7c3d9a6e0b2f58 on 2026-12-06T14:02Z
```

Had the change also edited a skill under `wfctl/agents/`, the review would
report one finding:

```markdown
### TR-001 · BLOCKER · open

- About: Policy
- Evidence: test-plan.md § Policy claims the exemption for a change with no
  runtime or agent-facing effect, and the change edits
  `wfctl/agents/skills/<skill>/SKILL.md`. testing-policy.md § Exemptions says
  "A change under `wfctl/agents/` is agent-facing and never qualifies."
- Why it matters: the plan would ship an agent-facing change with no test and
  no walkthrough.
- Response: write the plan at `light` depth, with an obligation for the edited
  skill and a walkthrough case after `install-skills`.
- Decides: maintainer
```
