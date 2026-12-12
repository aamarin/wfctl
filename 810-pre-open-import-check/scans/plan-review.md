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

## Review 2026-12-05T13:50Z

- Verdict: satisfied
- Reviewed: plan.md 09c301a3dcc521470a965b73c731f33bbac88c09, spec.md 754feb5c440ca5a8abbcea63809c5cd1c239094a, .specify/memory/constitution.md absent, research.md f7c9ff6a787af2f5cde429db88412558af688998, data-model.md a3aa56f725407765c82dd5323fef8a507823424a, quickstart.md b1ef2a3d8aed2b1844d59738ffbc2569e6128108, contracts/pre-open-output.md 12629b7e2121274b98d7a8cd4cdee21821fa9b67, design.md 50630ccccec293a75dae756608099eb9506f1115, test-plan.md 64e9216c1f25d55db5ae2cac79a09aef00577eaa, docs/architecture/design/810-import-check-existing-flags.md c2257b2682014c3271565237e7e396707f4c2643, docs/architecture/pre-open-runs-trunk-import-check.md 792eb1a3fc79d706bae42530062eaac1e9d1f95c, docs/architecture/pre-open-is-pipeline-step.md 22bedbe218688f2b2ce2f3662746c6b16421d54e, plan-review.plan.md 09c301a3dcc521470a965b73c731f33bbac88c09 (base)
- Review type: re-review (plan unchanged; spec.md, research.md, quickstart.md, and contracts/pre-open-output.md changed and were re-read in full)
- Open: BLOCKER 0 · MAJOR 0 · MINOR 5 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/810-pre-open-import-check/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-009) |
| Requirements and traceability | Outstanding (PR-010, PR-011) |
| Architecture and boundaries | Resolved (PR-005 fixed) |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013) |
| Security and reliability | Resolved (PR-007 fixed) |

### Findings

- **PR-001 to PR-008, fixed.** Fixed by the revised research.md R1 (`git
  ls-tree`), US2 and quickstart (a flat `wfctl/_new.py`), the "no merge base"
  trigger in US3 and the contract, C9 and C10 in the test plan, one indent and
  addition form across R5, data-model.md, and the contract, escaped additions
  under FR-013, and obligations O20 and O21.
- **PR-009, MINOR, open.** design.md §Level 1 still shows a missing trunk ref
  with the `import-approval:` prefix, the old addition form, and a
  baseline-only branch, which the spec and contract contradict.
- **PR-010, MINOR, open.** Test-plan O6 cites US3 AS2 for the exit-code
  outcome, which the revised spec numbers AS3.
- **PR-011, MINOR, open.** plan.md §Project Structure lists the earlier case
  set, leaves out `test_guard_entry.py`, and estimates 12 tests against 20
  cases.
- **PR-012, MINOR, open.** A git failure in the plain `--approvals` pass maps
  to a person problem, contradicting SC-003, and no case covers it. Tracked in
  #974.
- **PR-013, MINOR, open.** The rule check reads the working directory while
  the result binds the HEAD commit, which the plan relies on the `dirty` flag
  for without saying so. Tracked in #973.
