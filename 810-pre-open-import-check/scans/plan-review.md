# Plan review scan for #810

## Review 2026-12-04T21:09Z

- Verdict: satisfied
- Reviewed: plan.md 09c301a3dcc521470a965b73c731f33bbac88c09, spec.md aad0d25c9973406e91afc3477f5a0ea478eb18e2, .specify/memory/constitution.md absent, research.md 533a969661b82ddc6ecdfce4882fba1da56eb308, data-model.md a3aa56f725407765c82dd5323fef8a507823424a, quickstart.md ef94f536eee6f808971950834868964e711cd5c4, contracts/pre-open-output.md 30a4ce6007cb789bdf5cc22bc997c2b690b2fea7, design.md 50630ccccec293a75dae756608099eb9506f1115, test-plan.md ffc5a49bfc964f1dad02695cfe6c826e895d7b40, docs/architecture/design/810-import-check-existing-flags.md c2257b2682014c3271565237e7e396707f4c2643, docs/architecture/pre-open-runs-trunk-import-check.md 792eb1a3fc79d706bae42530062eaac1e9d1f95c, docs/architecture/pre-open-is-pipeline-step.md 22bedbe218688f2b2ce2f3662746c6b16421d54e
- Review type: full (no earlier report)
- Open: BLOCKER 0 · MAJOR 3 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/810-pre-open-import-check/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-006) |
| Requirements and traceability | Outstanding (PR-003, PR-008) |
| Architecture and boundaries | Outstanding (PR-005) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-004) |
| Security and reliability | Outstanding (PR-007) |

### Findings

- **PR-001, MAJOR, open.** Research R1 says `git cat-file -e` tells a missing
  script from a git failure. On git 2.43 both exit 128, and `_Git.run` raises
  the same error, so the plan would read any git failure as "no script".
  Stands because research.md R1 still says so.
- **PR-002, MAJOR, open.** A branch that adds only a baseline line also fails
  the rule check as a stale placement, so the widening scenarios need a flat
  `wfctl/_new.py` too. Stands because C2, C3, US2 AS2, and quickstart steps
  2 - 3 still assume the baseline line alone.
- **PR-003, MAJOR, open.** A missing trunk ref fails in `trunk_refs` before
  any check runs, so its error carries no `import-approval:` prefix, and C5's
  setup can't be reached. Stands because US3 AS1, C5, and the contract still
  describe it.
- **PR-004, MINOR, open.** C9 compares a constant R4 deletes.
- **PR-005, MINOR, open.** C10 runs the guard on `git status`, which never
  loads `_pre_open`, so it can't catch a breach of FR-011.
- **PR-006, MINOR, open.** The approval problem's indentation and addition
  text disagree across research R5, data-model.md, and the contract.
- **PR-007, MINOR, open.** Additions from `--json` print without escaping
  control characters, which `approve-imports` escapes.
- **PR-008, MINOR, open.** SC-004 and the mixed-trailer edge case have no
  obligation in the test plan.
