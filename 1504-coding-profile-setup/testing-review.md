# Testing review: Evaluation of how a personal coding skill is installed, invoked, and trusted

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | d78d364ef658ca28b25eceee5ec9226e351ad766 | test plan |
| agreed-scope.md | 87d2b0b64e1a825179ab693a1baa2dd20e3d2455 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | a47757f8f0ba4851e593ade0fe6b0af7668cb1e5 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: exemption claim
- Review type: first
- Context: fresh
- Rubric: Check 5 of the cross-references, then Exemption claims

## Findings

No finding. Every rubric part the scope lists ran.

1. The plan names an evaluation, its drawing, and a release note. The policy's exemption names `docs/` and release notes, and `git diff --stat origin/main...HEAD` lists only those three files.
2. Nothing under `wfctl/agents/` changes, and neither does anything else under `wfctl/`.
3. The plan lists the checks that still run.
4. The issue also asks for a dry run and a first real session. The plan says this PR delivers neither and doesn't close the issue, so the claim hides no missing file.
5. The reason in `exceptions/spec.md` agrees with the plan.

The code review group and the maintainer still confirm the claim at the PR.

## Disagreements

The policy's exemption covers this PR's three files. It doesn't cover the behavior in AC1 to AC8, which the plan also marks `exemption claimed`. The plan's rows say what is left, so this isn't a gap in this PR. But `wfctl scope check` counts that disposition as coverage and prints `8 of 8 agreed criteria have an obligation in the test plan`, though the dry run, the copy to another machine, and the real session haven't happened. That line isn't evidence that the criteria are met. The next PR for #1504 needs its own dispositions for them, and this PR's body should say `Part of #1504` and list what is left.
