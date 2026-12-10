# Plan review scan for #1065

## Review 2026-12-09T21:16Z

- Verdict: satisfied
- Reviewed: plan.md 5d288700946b190ddf804054b09fae648bebddb1, spec.md 8d807e1f6ea83b3c637c748ff0af184ddabe31bd, .specify/memory/constitution.md absent, design.md b1c25d5ec8f5db2ac619f91b6f55cbc1c169d15d, docs/architecture/design/refinement-fixes-named-findings.md 8fa69b81e067e94b30c333fea875a4d7de072fab, research.md 5538fa2aa8878e4aa015130f5726fe95005b1d7a, data-model.md 0fd9481d63cc1b21fa150c68416395378a135dc0, quickstart.md 2667125dbf02c4b6189f325f700afd6f127367ec, contracts/refinement-call.md 5122915126463a53e4b3888e3377ac9c0cfa26bd, test-plan.md e16ba3a5bbbfd29f0bb7e8b69f3daa9f6e9daa73, testing-review.md fd076a1b654977fbcb0f7f432f276391f88261e4
- Review type: full (no earlier report)
- Open: BLOCKER 0 · MAJOR 5 · MINOR 3 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1065-refinement-scope/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001, PR-002) |
| Architecture and boundaries | Outstanding (PR-003) |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-004, PR-005, PR-006, PR-007, PR-008) |
| Security and reliability | Deferred (the change edits skill and command text only, and touches no trust boundary) |

### Findings

- **PR-001, MAJOR, open.** Plan review's revise mode (`plan-review.md` §3 item 3) also runs `/test-planning` with "the finding" and no ID, and the plan's edits leave it out, so under the new step 2 that run would fix nothing. Stands because `plan.md` §Edits doesn't list it.
- **PR-002, MAJOR, open.** Two restart paths in `design-passes/SKILL.md` (lines 243-245 and 289-291) run `/test-planning` naming no finding. Stands because `plan.md` §Edits 3 changes only lines 174, 208, 227, and 280.
- **PR-003, MINOR, open.** `plan.md` §Edits 1.1 picks the report by caller name rather than by the `PR` or `TR` prefix, which puts caller knowledge back into `/test-planning` against the design record.
- **PR-004, MAJOR, open.** Carried from TR-001: no obligation or case covers revise mode's `/test-planning` run.
- **PR-005, MAJOR, open.** Carried from TR-002: the text cases don't assert that the old step 2 and caller sentences are gone.
- **PR-006, MAJOR, open.** Carried from TR-003: no walkthrough covers the no-named-finding or unmatched-ID branch.
- **PR-007, MINOR, open.** Carried from TR-004: C11 and C14 fail before the edit, but their `Fails before` is blank.
- **PR-008, MINOR, open.** Carried from TR-005: C5, C11, and C14 pin overlapping phrases in design passes step 4.

## Review 2026-12-09T21:23Z

- Verdict: satisfied
- Reviewed: plan.md ccc6871d7fded433a4c332914a6eb2bce2eeab0f, spec.md 477988c0e3fa515eb3d44487a5421a5c6de3c81e, .specify/memory/constitution.md absent, design.md b1c25d5ec8f5db2ac619f91b6f55cbc1c169d15d, docs/architecture/design/refinement-fixes-named-findings.md 8fa69b81e067e94b30c333fea875a4d7de072fab, research.md adddcabf51b61e4022307efb81398b1268fd7171, data-model.md 3605f16c132b8491fd3b8c4eed3d0a83439b37dc, quickstart.md 006eb4c8fa93f3521eb00921c19cd081d596ea64, contracts/refinement-call.md 5122915126463a53e4b3888e3377ac9c0cfa26bd, test-plan.md de16d08515f174fa9bbd45c742f3f175a07c855b, testing-review.md 43b4b82116e802cb81fcb24f5fe990f79701593e, plan-review.plan.md 5d288700946b190ddf804054b09fae648bebddb1 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 2 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/1065-refinement-scope/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011) |
| Architecture and boundaries | Resolved (PR-003 fixed) |
| Adversarial implementation and verification | Outstanding (PR-010) |
| Testing adequacy | Outstanding (PR-009) |
| Security and reliability | Deferred (the change edits skill and command text only, and touches no trust boundary) |

### Findings

- **PR-001, MAJOR, fixed.** Fixed by `plan.md` §Edits 2.2 and spec FR-011.
- **PR-002, MAJOR, fixed.** Fixed by `plan.md` §Edits 3.5 and 3.6.
- **PR-003, MINOR, fixed.** Fixed by `plan.md` §Edits 1.1, which picks the report from the ID's prefix.
- **PR-004 to PR-008, fixed.** Their `TR` findings are fixed in `testing-review.md`.
- **PR-009, MINOR, open.** Carried from TR-006: `test-planning/SKILL.md` "When to run it" item 2 still says step 5 runs it "with the testing review's findings", and no edit or case covers it.
- **PR-010, MAJOR, open.** `tests/test_testing_review_skill.py::test_the_planner_knows_step_5_hands_it_findings` asserts the step 2 sentence and the contract sentence the plan replaces, and `plan.md` §Edits 6 doesn't list it.
- **PR-011, MINOR, open.** spec SC-003 still counts four callers, the Validation Strategy names FR-001 to FR-009, and `plan.md` §Design records says the record lists the same four callers.

## Sign-off 2026-12-10T00:05Z

- Signed off: plan.md ff51fb4c0bc33c08c88098f1029a067011d22cc5
- Reason: Wording only: the Design records line now counts the nine places that run a refinement, matching the Edits section and the code. Fixes PR-011.
- Reviewed copy: compared
