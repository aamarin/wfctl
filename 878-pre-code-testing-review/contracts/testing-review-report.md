# Contract: `testing-review.md`

Readers: the `/plan-review` reviewer (carries open findings), step 4 of the
design passes (reads open BLOCKERs), a later testing review (carries IDs), #879's
post-code mode (reads the findings and inputs), and the maintainer.

## Sections, in order

````markdown
# Testing review: <the test plan's title>

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | <40 hex> | test plan |
| spec.md | <40 hex> | requirements |
| issue #<n> | <40 hex> | issue |
| docs/architecture/testing-policy.md | <40 hex> | testing policy |
| exceptions/spec.md | <40 hex or absent> | no-spec reason |

## Review scope

- Mode: pre-code
- Route: spec | no-spec
- Depth: exemption claim | light | full
- Review type: first | re-review of <the earlier report's planned part id>
- Context: fresh | same session (<why>)
- Rubric: <the rubric parts this depth runs>

## Findings

### TR-001 · BLOCKER · open

- About: O3
- Evidence: test-plan.md § Obligations O3 says "…"; spec.md FR-004 says "…".
- Why it matters: …
- Response: …
- Decides: maintainer   (only for an unstated outcome or an exemption outside policy)

## Disagreements

None.
````

## Rules

1. Identities use `cat <path> | git hash-object --stdin`, except the planned
   part, which uses the command in `data-model.md`, and the issue, which uses
   `wfctl issue content <n> | git hash-object --stdin`.
2. A file looked for and not found is `absent`. The report has no row for
   itself.
3. A finding with no open status is still listed, as `fixed`, with what fixed it.
4. With no finding, `## Findings` reads "No finding. Every rubric part the
   scope lists ran."
5. The report never says the plan is approved, rejected, or ready, and never
   says the tests are adequate.
