# Plan review scan for #809

## Review 2026-11-30T12:43Z

- Verdict: satisfied
- Reviewed: plan.md 3ae9bc06ff45161028de4f12e4d414e2ff08cf02, spec.md 8b7706ad19a8d2949daaf6c72bfa6fc173ef1540, .specify/memory/constitution.md absent, design.md a5b6d55f1460857565bc6f61d695dac388c47489, docs/architecture/design/809-check-returns-every-result.md 197311b4749b336e3acade8ce51a9a7c08409aec, docs/architecture/pre-open-is-pipeline-step.md fe26ebb2624441dec5a898d7d31dcc0e420f9d7b, research.md 4300c180321eab3f8c4ffedb49a5e43380fd4ab0, data-model.md 7fb555db27eb405d9cb9843f8f9534f2ca9f64f7, contracts/pre-open-cli.md 935c741ca3cc6b4f9867f3e511ef641b2b8eb902, quickstart.md e782f43a847c6a5efec2627d4c0b03a3049c993a
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 4 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /Users/andremarin/Development/wfctl-specs/809-pre-open-step/plan-review.md

The review ran in a fresh subagent context.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-010) |
| Requirements and traceability | Outstanding (PR-004, PR-007, PR-009, PR-011) |
| Architecture and boundaries | Outstanding (PR-001, PR-003) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-005, PR-006, PR-008, PR-012) |
| Security and reliability | Clear |

### Findings

- **PR-001, MAJOR, open.** `plan.md` doesn't say what `_pre_open.py` imports at module level. Stands because importing `_verify` or `_evidence` there loads them into the guard through the lazy `Problem` import, and `assess()` returning `_evidence.Assessment` makes the two modules import each other.
- **PR-002, MAJOR, open.** `Problem.lines` is undefined. Stands because the guard's tested refusal text and the step's text are different formats, and the plan doesn't say how one problem per record maps onto either.
- **PR-003, MAJOR, open.** Research R2 reads the mode inside `build_evidence`. Stands because `_infer_steps` and `build_report` already read it once per report and forbid a second read.
- **PR-004, MAJOR, open.** The level-2 record says a failed check is named in the step, and FR-005 writes nothing on failure. Stands because the spec's edge case also says "never done", which is false when an earlier result at the same HEAD stands.
- **PR-005, MINOR, open.** The trunk ref's source is unstated, and the guard takes it from `_review.trunk_refs(...)[0]`.
- **PR-006, MINOR, open.** The stall digest doesn't cover pre-open progress.
- **PR-007, MINOR, open.** Staleness ignores spec-folder changes after the run.
- **PR-008, MINOR, open.** A run on a dirty tree loops with no instruction to commit first.
- **PR-009, MINOR, open.** `check-body`'s staleness rules are unstated.
- **PR-010, MINOR, open.** The import check refuses exports named `record` or `load_record`, and `cli.py` must import through `wfctl.evidence`.
- **PR-011, MINOR, open.** The contract's `pre-open` event has no requirement behind it.
- **PR-012, MINOR, open.** `code_identity` runs twice per `status`, and verify and pre-open can disagree on dirtiness.

## Review 2026-11-30T12:50Z

- Verdict: satisfied
- Reviewed: plan.md efdbdb7ec7751df06c6ba3b31036360961c6bbba, spec.md acd0e86bfe4c9aafd7b918c3f32d3d5663fe30eb, .specify/memory/constitution.md absent, design.md a5b6d55f1460857565bc6f61d695dac388c47489, docs/architecture/design/809-check-returns-every-result.md 197311b4749b336e3acade8ce51a9a7c08409aec, docs/architecture/pre-open-is-pipeline-step.md fe26ebb2624441dec5a898d7d31dcc0e420f9d7b, research.md 3759c2adfe7df8e1941cae90bc7645599c2e5101, data-model.md 0f75d5c099dca6dde9b97b25b088955a2ccf409f, contracts/pre-open-cli.md 9c6a441889999162916f809d9daf4008759ac9aa, quickstart.md e782f43a847c6a5efec2627d4c0b03a3049c993a, plan-review.plan.md 3ae9bc06ff45161028de4f12e4d414e2ff08cf02 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 5 · Fixed since the earlier review: 9
- Detail: /Users/andremarin/Development/wfctl-specs/809-pre-open-step/plan-review.md

The review ran in a fresh subagent context.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-010 fixed) |
| Requirements and traceability | Outstanding (PR-004, PR-014) |
| Architecture and boundaries | Outstanding (PR-013) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-012, PR-015) |
| Security and reliability | Clear |

### Findings

- **PR-001, MAJOR, fixed.** Fixed by plan note 1, standard-library-only module imports, and note 10, `assess()` returning a plain tuple.
- **PR-002, MAJOR, fixed.** Fixed by notes 2 - 5, which define `lines` per problem and build the guard's unchanged text from them.
- **PR-003, MAJOR, fixed.** Fixed by note 9 and research R2: `_infer_steps` sets the mode on `Evidence`.
- **PR-004, MAJOR, open.** `809-check-returns-every-result.md` §Consequences still says a check that can't finish writes no pre-open result, while the spec, plan, data model, and contract write one with the error. Stands because the design record wasn't updated.
- **PR-005, PR-007, PR-008, PR-009, PR-010, PR-011, fixed.** Fixed by notes 6, the accepted-without-change paragraph, 14, 15, 16, and 17.
- **PR-006, MINOR, open.** `_stall.find_stall` has a label only for `review`, so a `pre-open` stall names spec, plan, and tasks files, and §Project Structure leaves out `_stall.py`.
- **PR-012, MINOR, open.** Performance Goals still says `status` adds no git call, against note 11.
- **PR-013, MINOR, open.** Note 1's function-level import of `_record_gate` stops `CHECKS` being a module-level tuple, and a module-level import of it is safe.
- **PR-014, MINOR, open.** The contract and data model still carry the unaccepted line, the closing line, the `check-body` line, and the run function's name from before the revision.
- **PR-015, MINOR, open.** Note 6 omits the `branch=` argument the guard passes to `trunk_refs`, and doesn't say the lookup runs inside the error handling.
