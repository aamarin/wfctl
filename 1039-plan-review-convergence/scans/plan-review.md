# Plan review scan for #1039

## Review 2026-12-14T13:16Z

- Verdict: unsatisfied
- Reviewed: plan.md b7aa7fc2a9aee00e7b45fa4455b0d44c7b087922, spec.md 1df2792f7564d8239a490c2ddbb22d602f100421, .specify/memory/constitution.md absent, design.md b90f503c73003c6ece27988bcd8831f322b9c8ed, docs/architecture/design/1039-plan-majors-resolved-in-review-run.md 23be29c24b69139a8fe6168b5b71d2eb349126ff, docs/architecture/design/1039-plan-repeats-counted-from-report.md f0fd41d1ef22a5804bb61bc1f83539ea8175da0d, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, research.md 877b62cb0ed59800fbc2ebaaa313360647034873, data-model.md 5ffba31d4f18cbce902e558b3c9f24b187e57d06, quickstart.md cca3b2a03be165d8d75ac208515b90e9a094348b, contracts/report-and-handoff.md cd82cf109ffbde58c209b1c910259f1d3d8f1c2c, test-plan.md c86df336f05e40da2fc294a3de79aa99d914d0a7, testing-review.md 33f7a02484ba9b0afd53ec74e33c4c2db0a0bf83, docs/architecture/scans/1040-evaluation.md 912ff9d2978325b303b2654e5e119dab113aa59f, .agents/skills/resolving-engineering-findings/references/reassessment.md 8009d9d8a970012d7376f524aa0aea0eb53c672a
- Review type: full (no earlier report, and no plan copy)
- Open: BLOCKER 4 · MAJOR 14 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1039-plan-review-convergence/plan-review.md
- Reason: first

The worktree guard refused the plan copy into the spec folder, so no `plan-review.plan.md` exists, and the next run reviews in full.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-018, PR-020, PR-021, PR-022, PR-024, PR-025, PR-026) |
| Architecture and boundaries | Outstanding (PR-016, PR-019) |
| Adversarial implementation and verification | Outstanding (PR-014, PR-015, PR-023) |
| Testing adequacy | Outstanding (PR-001 - PR-013, carried from TR-001 - TR-013) |
| Security and reliability | Outstanding (PR-017) |

### Findings

- **PR-001, BLOCKER, open.** From TR-001. No obligation shows that dispositions set under auto-approve reach the PR body (`spec.md §US2 AS4`, `§US1 AS5`). Stands because O7 stops at the handoff line.
- **PR-002, BLOCKER, open.** From TR-002. No source says how an open MAJOR that cites `test-plan.md` is resolved. Decides: maintainer.
- **PR-003, BLOCKER, open.** From TR-003. A skipped or interrupted continuation, the risk the record `1039-plan-majors-resolved-in-review-run` names, has no obligation and no accepted risk. Decides: maintainer.
- **PR-004, BLOCKER, open.** From TR-004. O14 reuses C16, which tests BLOCKER routing and not FR-015's cap, MINORs, or sign-off.
- **PR-005 - PR-011, MAJOR, open.** From TR-005 - TR-011: the walkthrough's mode row, C11 skipping `SKILL.md` step 5, the user's answers to the table, the dangling `Repeats` edge case, the P5 reason, the grants for issue filing and `design-levels`, and the success criteria with no obligation.
- **PR-014, MAJOR, open.** `Repeats` doesn't say which earlier ID to link, so linking each instance to the first finding keeps the count at one (`spec.md §FR-008`, `data-model.md §Finding`).
- **PR-015, MAJOR, open.** A deferred or rejected MAJOR stays open in later reports, and the continuation isn't told to skip it, so each round files the same issue again (`plan.md §Design 4.3`, `§4.6`).
- **PR-016, MAJOR, open.** Widening the revise row overlaps the section 1 row that stops on rejected BLOCKERs (`plan.md §Design 4.1`).
- **PR-017, MAJOR, open.** A security MAJOR put to the user under auto-approve has nothing holding the pass, since wfctl holds only on BLOCKERs (`plan.md §Design 4.7`, `wfctl/_plan_review.py`).
- **PR-018, MAJOR, open.** The cap revocation never fires on a `done` pass, so US5 AS2 has no path (`wfctl/cli.py` `_apply_review_cap`).
- **PR-019, MAJOR, open.** In the no-subagent fallback, the run that loads the skill also edits the plan, against `plan-review-boundaries`.
- **PR-020, MAJOR, open.** The attended table takes in BLOCKERs, which FR-005 and the contract don't ask for.
- **PR-012, PR-013, PR-021 - PR-026, MINOR, open.** C12's `Shows`, a P3 text-only guard, the contract's spelling of the two lines wfctl reads, C20 missing from the plan's test list, command sentences the continuation contradicts, file counts and #1040 numbering, the dropped complexity-table reading, and the Assumption Challenge check placed only in re-review.

## Review 2026-12-14T13:26Z

- Verdict: satisfied
- Reviewed: plan.md b7aa7fc2a9aee00e7b45fa4455b0d44c7b087922, spec.md 1df2792f7564d8239a490c2ddbb22d602f100421, .specify/memory/constitution.md absent, design.md b90f503c73003c6ece27988bcd8831f322b9c8ed, docs/architecture/design/1039-plan-majors-resolved-in-review-run.md 23be29c24b69139a8fe6168b5b71d2eb349126ff, docs/architecture/design/1039-plan-repeats-counted-from-report.md f0fd41d1ef22a5804bb61bc1f83539ea8175da0d, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, research.md 877b62cb0ed59800fbc2ebaaa313360647034873, data-model.md 5ffba31d4f18cbce902e558b3c9f24b187e57d06, quickstart.md cca3b2a03be165d8d75ac208515b90e9a094348b, contracts/report-and-handoff.md cd82cf109ffbde58c209b1c910259f1d3d8f1c2c, test-plan.md cde8e5a7b3e9791aadefb18e82bfb8406bf3b49d, testing-review.md 530c632865ef7c190c91a4e90e7f856516f9150c, docs/architecture/scans/1040-evaluation.md 912ff9d2978325b303b2654e5e119dab113aa59f, .agents/skills/resolving-engineering-findings/references/reassessment.md 8009d9d8a970012d7376f524aa0aea0eb53c672a
- Review type: full (no plan copy from the earlier review)
- Open: BLOCKER 0 · MAJOR 16 · MINOR 11 · Fixed since the earlier review: 4
- Detail: /home/pfms/wfctl-specs/1039-plan-review-convergence/plan-review.md
- Reason: correction
- From fixes: 4

The plan copy was made this round and matches the `plan.md` row.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-018, PR-020, PR-021, PR-022, PR-024, PR-025, PR-026, PR-031) |
| Architecture and boundaries | Outstanding (PR-016, PR-019) |
| Adversarial implementation and verification | Outstanding (PR-014, PR-015, PR-023) |
| Testing adequacy | Outstanding (PR-005 - PR-013, PR-027 - PR-030; PR-001 - PR-004 fixed) |
| Security and reliability | Outstanding (PR-017) |

### Findings

- **PR-001 - PR-004, BLOCKER, fixed.** Fixed by the test plan's O22, C21 - C24, and escalations E1 and E2, which the testing review marks fixed. E1 and E2 still wait on the maintainer.
- **PR-005 - PR-013, open.** Carried from TR-005 - TR-013, unchanged since round 1.
- **PR-027, MAJOR, open.** From TR-014. O22 leaves out the reassessment, which `design.md` says the PR body lists.
- **PR-028 - PR-030, MINOR, open.** From TR-015 - TR-017: completion criteria, C16's back-reference, and O14's mixed disposition.
- **PR-014 - PR-026, open.** The plan's own findings from round 1. They stand, since `plan.md` is unchanged. PR-022 now also covers C21 - C24 missing from `plan.md §Design 6`.
- **PR-031, MAJOR, open.** `plan.md` doesn't say that the continuation's handling of a MAJOR citing `test-plan.md` waits on E1, or that the PR body names the E2 risk.

## Review 2026-12-14T13:42Z

- Verdict: satisfied
- Reviewed: plan.md 5da866d0b62c29f824d8137a3e880533e2fd1264, spec.md 6d29ccc530af882be697dfff7bab29e5aae6c601, .specify/memory/constitution.md absent, design.md 32ab47805f863e9230b1c2a66ae2dbadfe48a198, docs/architecture/design/1039-plan-majors-resolved-in-review-run.md 23be29c24b69139a8fe6168b5b71d2eb349126ff, docs/architecture/design/1039-plan-repeats-counted-from-report.md f0fd41d1ef22a5804bb61bc1f83539ea8175da0d, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, research.md 23bf710431beef7e171506ababf713c05b79ad5e, data-model.md 8e1cdd37f474673b6af8c49bfec89baa7f47599e, quickstart.md cca3b2a03be165d8d75ac208515b90e9a094348b, contracts/report-and-handoff.md 07abe88418cc3fbfca472eb05403d26e65e64c76, test-plan.md 2d69f84d8142339601191537a34b5980520317cc, testing-review.md b7d4d1724d46d5fcc27031e9abee98417af26403, docs/architecture/scans/1040-evaluation.md 912ff9d2978325b303b2654e5e119dab113aa59f, .agents/skills/resolving-engineering-findings/references/reassessment.md 8009d9d8a970012d7376f524aa0aea0eb53c672a, wfctl/agents/commands/plan-review.md 99e64c6e42c799df06d1cc2b17eaeeacf9cba4f7, plan-review.plan.md b7aa7fc2a9aee00e7b45fa4455b0d44c7b087922 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 6 · Fixed since the earlier review: 30
- Detail: /home/pfms/wfctl-specs/1039-plan-review-convergence/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-038, PR-040, PR-041, PR-042) |
| Architecture and boundaries | Outstanding (PR-019, waits on the maintainer) |
| Adversarial implementation and verification | Resolved (PR-014, PR-015, PR-023 fixed) |
| Testing adequacy | Outstanding (PR-032 - PR-037, carried from TR-018 - TR-023) |
| Security and reliability | Outstanding (PR-039) |

### Findings

- **PR-001 - PR-018, PR-020 - PR-031, fixed.** Fixed by the round 2 revision of `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, the contract, and the test plan's refinement.
- **PR-019, MAJOR, open.** The in-place fallback still conflicts with `plan-review-boundaries`, and `spec.md §Edge Cases` states the opposite of the plan's proposal. Waits on the maintainer (E3).
- **PR-032 - PR-037, open.** From TR-018 - TR-023: no obligation for the interim rule on a MAJOR citing only `test-plan.md` (MAJOR), C27 and C10 looking under the gitignored `.agents/skills/` (MAJOR), and four MINORs on O28's source, C24's `Fails before`, C29's fixture, and the C20 back-reference.
- **PR-038, MAJOR, open.** `spec.md` and `design.md` still count a `Repeats` chain and limit the check to a re-review, while `plan.md` counts the whole family in any carrying review.
- **PR-039, MAJOR, open.** `wfctl report-block` records a host refusal, holds whatever step is current, and the agent can lift it with `report-action`, so it isn't a hold on plan review.
- **PR-040, MAJOR, open.** Nothing that writes the PR body, such as `opening-a-change`, is told to read the handoff lines or `## Reassessment`.
- **PR-041, MINOR, open.** The plan doesn't name the revise-row clause that gains MAJOR, and "then stops" contradicts #1174's hand-back after an edit.
- **PR-042, MINOR, open.** The plan calls E2 an accepted risk, and nobody has accepted it.

## Review 2026-12-14T14:47Z

- Verdict: unsatisfied
- Reviewed: plan.md 82e1f215e40d2996bbedcb5da69e0936ab3018a1, spec.md 009361295a15ac96b7be597f6aaae8760ef134b0, .specify/memory/constitution.md absent, design.md 51078718b0e642623e19ee860b9faada5a7aa575, docs/architecture/design/1039-plan-majors-resolved-in-review-run.md 6d2f24f2a91303e29b3c4e3499d7cdf921c17161, docs/architecture/design/1039-plan-repeats-counted-from-report.md 9380bb6c002eac538001d125806517bff3730eb8, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, research.md 9f10692b962ae7cb46bd7ba541542381df293548, data-model.md 46d26d4e1634b50cb48edc1f7da4835d8c15d317, quickstart.md 47cc2dee997eb054e29385e79a807caacb729a83, contracts/report-and-handoff.md 32a5ec92ed10f7df6ca6e3f1c526cfabee884f30, test-plan.md 53354b82883dece2d32f669f496dbb405b5d9b85, testing-review.md 98a2a91ad725ff7727ae683f4494ecb6942359bd, docs/architecture/scans/1040-evaluation.md 912ff9d2978325b303b2654e5e119dab113aa59f, .agents/skills/resolving-engineering-findings/references/reassessment.md 8009d9d8a970012d7376f524aa0aea0eb53c672a, wfctl/agents/commands/plan-review.md 99e64c6e42c799df06d1cc2b17eaeeacf9cba4f7, plan-review.plan.md 5da866d0b62c29f824d8137a3e880533e2fd1264 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 6 · MINOR 9 · Fixed since the earlier review: 12
- Detail: /home/pfms/wfctl-specs/1039-plan-review-convergence/plan-review.md
- Reason: correction
- From fixes: 6

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-052) |
| Requirements and traceability | Outstanding (PR-052, PR-053, PR-057, PR-058) |
| Architecture and boundaries | Outstanding (PR-054) |
| Adversarial implementation and verification | Outstanding (PR-053, PR-055, PR-056) |
| Testing adequacy | Outstanding (PR-043 - PR-051, carried from TR-024 - TR-032) |
| Security and reliability | Resolved (PR-039 fixed) |

### Findings

- **PR-001 - PR-042, fixed.** Round 3's twelve open findings are fixed by the approved redesign in `plan.md §Reassessment`, applied to the spec, design, plan, data model, contract, research, quickstart, test plan, and both `1039-` records.
- **PR-043 - PR-046, MAJOR, open.** From TR-024 - TR-027: no case checks a maintainer answer's who and where, O26 and C26 always stop after revising, no case reads the five command sentences that must name the continuation, and no case pins the `### <first ID>` heading both sides use.
- **PR-047 - PR-051, MINOR, open.** From TR-028 - TR-032: reassessment item 3's input, the missing `plan-review-boundaries` input row, C29's unreachable `Fails before`, O36's "edits `plan.md` for none of it", and the one-definition check.
- **PR-052, BLOCKER, open.** "Open for the maintainer" item 3 (E2) has no answer, which FR-017 grades a BLOCKER. Waits on the maintainer.
- **PR-053, MAJOR, open.** After an in-place review, no mode row starts the "run in a fresh context" the undecided MAJORs wait for, so they reach tasks with no disposition. Same family as PR-001.
- **PR-054, MAJOR, open.** The rubric edits in `§Design 3.4` and `3.5` put the pipeline's names into the skill, which `plan-review-boundaries` keeps in the command's section 4.
- **PR-055 - PR-058, MINOR, open.** A maintainer-decision BLOCKER reaches the stall count rather than a stop row; the stop row needs "and no undecided MAJOR is open" (same family as PR-016); leftover "chain" and "four changes" wording (same family as PR-021); and a declined MAJOR's check lives only in the unpushed handoff (same family as PR-040).

## Review 2026-12-14T17:09Z

- Verdict: unsatisfied
- Reviewed: plan.md 3add92160afbc54f5ce25563b30e1bbf27f57280, spec.md b0e448b9d1b135f1bd56c5c49c8ef611b746065a, .specify/memory/constitution.md absent, design.md c9c1210d4e643870e710018c63501185a35681f3, docs/architecture/design/1039-plan-majors-resolved-in-review-run.md 91239bd8056e6c36e5ced6590cf483c0671775e3, docs/architecture/design/1039-plan-repeats-counted-from-report.md 97c040492409555bb8644ba67f9a9ca6685814fc, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, research.md 9f10692b962ae7cb46bd7ba541542381df293548, data-model.md 46d26d4e1634b50cb48edc1f7da4835d8c15d317, quickstart.md 47cc2dee997eb054e29385e79a807caacb729a83, contracts/report-and-handoff.md 32a5ec92ed10f7df6ca6e3f1c526cfabee884f30, test-plan.md 23397f1f87229ec7a0653b456a8b29ce889d5107, testing-review.md fda95f8d57c3967fd4d3c7bcd81c5b820b8f9cd9, docs/architecture/scans/1040-evaluation.md 912ff9d2978325b303b2654e5e119dab113aa59f, .agents/skills/resolving-engineering-findings/references/reassessment.md 8009d9d8a970012d7376f524aa0aea0eb53c672a, wfctl/agents/commands/plan-review.md 99e64c6e42c799df06d1cc2b17eaeeacf9cba4f7, wfctl/agents/commands/speckit.tasks.md 1120e4aa9ef01ae76d672ac1589f4ebba7ce69c8, plan-review.plan.md 82e1f215e40d2996bbedcb5da69e0936ab3018a1 (base)
- Review type: re-review, targeted by the maintainer to the PR-043 to PR-058 corrections and their dependencies
- Open: BLOCKER 1 · MAJOR 1 · MINOR 3 · Fixed since the earlier review: 15
- Detail: /home/pfms/wfctl-specs/1039-plan-review-convergence/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-059) |
| Requirements and traceability | Outstanding (PR-053, PR-061) |
| Architecture and boundaries | Resolved (PR-054 fixed) |
| Adversarial implementation and verification | Outstanding (PR-053, PR-060, PR-062) |
| Testing adequacy | Outstanding (PR-059, carried from TR-033) |
| Security and reliability | Resolved (no finding open on the hold paths) |

### Findings

- **PR-043 - PR-051, fixed.** The testing review marks TR-024 - TR-032 fixed, each by a correction in `test-plan.md`.
- **PR-052, BLOCKER, fixed.** "Open for the maintainer" item 3 records the maintainer's answer to E2, naming who and where.
- **PR-054 - PR-058, fixed.** The rubric is pipeline-neutral again, the stop row covers maintainer items and excludes an undecided MAJOR, the leftover wording is gone, and the handoff exception is a named limitation.
- **PR-053, MAJOR, open.** A `done` pass with an undecided MAJOR and matching inputs matches no mode row, since the revise row's first cell still requires `in_progress` with a BLOCKER annotation.
- **PR-059, BLOCKER, open.** Carried from TR-033: the test plan's issue #1039 row is stale after the maintainer's edit. "Open for the maintainer" item 4 records the maintainer's scope answer, and the finding stays open while TR-033 is open in `testing-review.md`.
- **PR-060, MINOR, open.** The stop row's maintainer-item clause overlaps the revise row. It's the third finding in its family, after PR-016 and PR-056.
- **PR-061, MINOR, open.** `design.md` still says five files and doesn't describe the tasks-command step.
- **PR-062, MINOR, open.** The tasks command's new step reads the handoff and has no `wfctl state-dir` grant.
- The plan copy wasn't refreshed. The worktree guard refused `cp` into the spec folder, so `plan-review.plan.md` is still the round 4 plan, and the next run reviews in full.

## Sign-off 2026-12-14T17:53Z

- Signed off: plan.md c6bda977c2e4d4727b47330f32bc56e6d4e3724a
- Reason: Targeted review at 17:09Z fixed 15 of round 4's 16 findings. PR-059 (TR-033) is answered by the maintainer's scope decision, recorded in plan.md "Open for the maintainer" item 4 and #1039 issuecomment-7706987439. PR-053 is fixed by the one-clause §Design 4.1 edit adding a done row that selects revise, checked by hand against the mode table. PR-060 to PR-062 are MINOR and stay recorded with no action, per FR-015.
- Reviewed copy: missing
