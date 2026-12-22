# Plan review scan for #1298

## Review 2026-12-21T01:51Z

- Verdict: unsatisfied
- Reviewed: plan.md 9e30534cddeb94125a217bbf6dd869312e5bf005, spec.md fb9dd51402d20958508a030df543ec7b738df749, .specify/memory/constitution.md absent, design.md 352c563150be7bb8da71c801b514818029fc046a, research.md f9a0963098f7b7b82b6aaf3440444d267a8e0960, data-model.md fcabb4d3914ed5d3209e69743898a1be8585e7df, quickstart.md ae9e3292c27fc81ef3337d4d405d908f42b72536, contracts/finding-table.md fe2bfd2cdc5bcead63d0b8c30f1777e515cb365f, contracts/scope-save.md 85f8b81c99c28c00de372b3eb53bdef32ef52f22, agreed-scope.md 7ac48a052f8273da5bcd7c9f3410d85fece42fd2, test-plan.md (planned part) 6b52c1034e31d0a6e71cc4c4fdadc9fe6cad43b9, testing-review.md 9599273ae5d846f5311581ff74ecdbc8efe386ad, docs/architecture/finding-records-beside-reports.md 6036b7d39c5263f23e65a2cb863c58a7fb75b679, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b
- Review type: full (no earlier report)
- Open: BLOCKER 2 · MAJOR 9 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1298-finding-judgment/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012, PR-016) |
| Architecture and boundaries | Outstanding (PR-010, PR-011, PR-014) |
| Adversarial implementation and verification | Outstanding (PR-013, PR-015) |
| Testing adequacy | Outstanding (PR-001 - PR-009) |
| Security and reliability | Outstanding (PR-010) |

### Findings

- **PR-001, BLOCKER, open.** TR-001: no case shows a complete consequential row is accepted and its fields stored, so code that only refuses would pass. Stands because FR-006 has no obligation.
- **PR-010, BLOCKER, open.** `data-model.md` rule 1 requires `requirement` on every consequential row, and rule 5 refuses it on a withheld security finding, so no security table can pass.
- **PR-002 - PR-006, MAJOR, open.** Carried from TR-002 - TR-006: the rerun rubric isn't fixed before the runs, the reruns' expected results have no input, C13 doesn't pin every invocation, three edge cases and one scenario have no case, and the amended record isn't an input.
- **PR-011, MAJOR, open.** New required fields in the shared shape checks would also run on `_rounds.py`'s stored-entry reader and refuse records written before the change.
- **PR-012, MAJOR, open.** A plan or testing round entry can have no disposition, so `research.md` §2 is wrong for those rounds.
- **PR-013, MAJOR, open.** The maintainer's accept of the amended record has no "Open for the maintainer" item.
- **PR-016, MAJOR, open.** No field holds the investigation answers the design puts in the record.
- **PR-007 - PR-009, PR-014, PR-015, MINOR, open.** Recorded in the report.

## Review 2026-12-21T04:36Z

- Verdict: satisfied
- Reviewed: plan.md c14f928a009e190c5bc9c3d8673bd6a8c653786e, spec.md fb9dd51402d20958508a030df543ec7b738df749, .specify/memory/constitution.md absent, design.md 352c563150be7bb8da71c801b514818029fc046a, research.md f9a0963098f7b7b82b6aaf3440444d267a8e0960, data-model.md ac9ce576eef64e334743d595384bf8ac04445a1f, quickstart.md ae9e3292c27fc81ef3337d4d405d908f42b72536, contracts/finding-table.md 7ee594686bd2a818dfb79b77b457d573a5848c61, contracts/scope-save.md 85f8b81c99c28c00de372b3eb53bdef32ef52f22, agreed-scope.md 7ac48a052f8273da5bcd7c9f3410d85fece42fd2, test-plan.md (planned part) 867db634bbc55c06f387b710ea30a5d63b89f58e, testing-review.md a7e5ede43c5754a25e07e4820356dfaa726b8d38, docs/architecture/finding-records-beside-reports.md 48a6704b13c31b458a3bc9196925da9222016b2b, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, plan-review.plan.md 9e30534cddeb94125a217bbf6dd869312e5bf005 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 7 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1298-finding-judgment/plan-review.md
- Reason: correction
- From fixes: 7

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-022, PR-023) |
| Architecture and boundaries | Outstanding (PR-013, PR-014) |
| Adversarial implementation and verification | Resolved (PR-010, PR-011, PR-012, PR-015, PR-016 fixed) |
| Testing adequacy | Outstanding (PR-007 - PR-009, PR-017 - PR-021) |
| Security and reliability | Outstanding (PR-022) |

### Findings

- **PR-013, MAJOR, open.** The maintainer's accept of the amended record has no "Open for the maintainer" item. Carried with the maintainer's round 001 rejection, whose check still holds.
- **PR-017, MAJOR, open.** TR-010: no case records a withheld security row that leaves off `requirement`.
- **PR-018, MAJOR, open.** TR-011: the `investigation` object's rules have no obligation or case.
- **PR-019, MAJOR, open.** TR-012: C28 reads a record from before the change only through the plan review path.
- **PR-022, MAJOR, open.** The record and the spec don't name `investigation` among the fields withheld on a security finding.
- **PR-007 - PR-009, PR-014, PR-020, PR-021, PR-023, MINOR, open.** Recorded in the report.
- **PR-001 - PR-006, PR-010 - PR-012, PR-015, PR-016, fixed.** Each fix is cited in the report.

## Review 2026-12-21T13:29Z

- Verdict: satisfied
- Reviewed: plan.md 76009b3179c4dc6b85a26c862493db83d7f362ec, spec.md 87005f3d917eb5a4143ed5a52624635ad2da3e96, .specify/memory/constitution.md absent, design.md 352c563150be7bb8da71c801b514818029fc046a, research.md f9a0963098f7b7b82b6aaf3440444d267a8e0960, data-model.md 8e1021b19ddffd9b62d24437dac8f944816accf6, quickstart.md ae9e3292c27fc81ef3337d4d405d908f42b72536, contracts/finding-table.md 2b0bf51fced3bc4006f60dc539fcf87ac08ef0d1, contracts/scope-save.md 85f8b81c99c28c00de372b3eb53bdef32ef52f22, agreed-scope.md 7ac48a052f8273da5bcd7c9f3410d85fece42fd2, test-plan.md (planned part) 049b4600ca3fee8752e26920bef1556361180f3c, testing-review.md 237049e8728941729df491a8fb718bc0f3c66102, docs/architecture/finding-records-beside-reports.md 45da77148daea284698ba9e746d62ce83c3b13a3, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, plan-review.plan.md c14f928a009e190c5bc9c3d8673bd6a8c653786e (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 5 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/1298-finding-judgment/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-022, PR-023 fixed) |
| Architecture and boundaries | Outstanding (PR-013) |
| Adversarial implementation and verification | Outstanding (PR-027) |
| Testing adequacy | Outstanding (PR-008, PR-009, PR-021, PR-024 - PR-026) |
| Security and reliability | Outstanding (PR-024) |

### Findings

- **PR-013, MAJOR, open.** The maintainer's accept of the amended record has no "Open for the maintainer" item. Carried with the maintainer's rejection of 2026-12-21, whose check still holds.
- **PR-024, MAJOR, open.** TR-015: no case gives the new fields' withholding a branch-only `file_security_findings` or a failed trunk read (W9, W10).
- **PR-025, MAJOR, open.** TR-016: no case reads an entry written after the change back through the next round, the `review start` brief, or `wfctl measure`.
- **PR-008, PR-009, PR-021, PR-026, PR-027, MINOR, open.** Recorded in the report.
- **PR-007, PR-014, PR-017 - PR-020, PR-022, PR-023, fixed.** Each fix is cited in the report.

## Sign-off 2026-12-21T15:43Z

- Signed off: plan.md a93717092ac292e87dd30afb2fb270cc3e5afd85
- Reason: Round 005's two testing findings (TR-020, TR-021) were fixed by writing every unit case's rows as data that the probes and tests both load, and all 259 probes pass against today's code; the maintainer chose sign-off over another review round on 2026-12-21.
- Reviewed copy: missing

## Review 2026-12-21T22:46Z

- Verdict: unsatisfied
- Reviewed: plan.md f260f12a24f15fce2340a218e762765748a09912, spec.md 9e994864d946b6e5c2b07ba9f516b30c2a23a325, .specify/memory/constitution.md absent, design.md 352c563150be7bb8da71c801b514818029fc046a, research.md 10cf07f5bed6873c684cb63811a4595290b0f934, data-model.md 57f9bece529f637e4fc3979e72f6cfa7f20fdf77, quickstart.md 5dc391cfe4e420d6115f6337cdd585f8e704f10b, contracts/finding-table.md c20e054b9af00faa7fca2fafce4e30ed7483a9ea, contracts/scope-save.md 38ca3d66ee420a4daeb89b633e4e898c4280a1c1, contracts/status-checks.md 4f0f2bf4301835ed1722ffffab9ac324bcd28883, agreed-scope.md 3b9c955ac20c5aff880738bbdde12263bfcf0c80, test-plan.md (planned part) d148b699ae1644588858872b33f7a5e42e2ceb94, testing-review.md c9325fc83340309e62d51829633144d0e68f9361, docs/architecture/finding-records-beside-reports.md 7a6c1b894a5b9c6a3fe1905e3a309c7e4d159d27, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b
- Review type: full (the plan copy was round 002's, so it was treated as missing)
- Open: BLOCKER 1 · MAJOR 14 · MINOR 6 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1298-finding-judgment/plan-review.md
- Reason: changed-input

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-036, PR-043, PR-046, PR-047) |
| Architecture and boundaries | Outstanding (PR-013, PR-038, PR-040, PR-041, PR-045) |
| Adversarial implementation and verification | Outstanding (PR-037, PR-039, PR-042, PR-044) |
| Testing adequacy | Outstanding (PR-028 to PR-035, from TR-022 to TR-029) |
| Security and reliability | Outstanding (PR-041, not material under the security lens) |

### Findings

- **PR-028, BLOCKER, open.** TR-022: a blank line ends test-plan.md's `Cases` table before C38, so wfctl's readers never see C38 - C50, and C49 is missing from the completion criteria.
- **PR-013, PR-029 - PR-034, PR-036 - PR-042, MAJOR, open.** PR-029 - PR-034 carry TR-023 - TR-028. PR-036 - PR-042 are the reviewer's own, on the information contract, the readiness table, the waiver sources, the materiality-only row, and `material_of`'s withholding. PR-041 repeats PR-027's class, so the plan's § Reassessment stop rule applies.
- **PR-035, PR-043 - PR-047, MINOR, open.** Detail in the report.
- **PR-008, PR-009, PR-021, PR-024 - PR-027, fixed.** Fixed by TR-008, TR-009, TR-014 - TR-017, and plan.md § Where the checks run item 5.

## Review 2026-12-22T00:09Z

- Verdict: satisfied
- Reviewed: plan.md 33725a83b2effdc037696063f75e2ea8e89e8c1c, spec.md f6fa6bafa71608a21805aaa025ceb68aa4318ce1, .specify/memory/constitution.md absent, design.md 352c563150be7bb8da71c801b514818029fc046a, research.md 10cf07f5bed6873c684cb63811a4595290b0f934, data-model.md 57f9bece529f637e4fc3979e72f6cfa7f20fdf77, quickstart.md 5dc391cfe4e420d6115f6337cdd585f8e704f10b, contracts/finding-table.md 205b2a4ca85a4730b1b6f42a777d48f6b158d658, contracts/scope-save.md 38ca3d66ee420a4daeb89b633e4e898c4280a1c1, contracts/status-checks.md fe883db455548e58e58bf59f28e66de076e2c036, agreed-scope.md 3b9c955ac20c5aff880738bbdde12263bfcf0c80, test-plan.md (planned part) 3c260eea34845e5cbd999508ff4c4da06941efed, testing-review.md 8ae558ad17aa3b296c4e58aaf78471f18b0e8c90, verification-gap.md 61b332a420c05df46a901fba75246897eaa79f1d, probes/round006-results.md 3da1b816f92c887c86ee3dfcce753be5f7a03c81, docs/architecture/finding-records-beside-reports.md 7a6c1b894a5b9c6a3fe1905e3a309c7e4d159d27, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, plan-review.plan.md f260f12a24f15fce2340a218e762765748a09912 (base)
- Review type: re-review, narrow (the maintainer limited round 007 to the six round 006 design corrections, the PR-038 addition, and what they affect)
- Open: BLOCKER 0 · MAJOR 7 · MINOR 9 · Fixed since the earlier review: 17
- Detail: /home/pfms/wfctl-specs/1298-finding-judgment/plan-review.md
- Reason: correction
- From fixes: 3

The reviewer's session couldn't write the plan copy, because the worktree guard refused `cp`. The invoking session copied it afterward, and the copy's identity now matches the report's `plan.md` row (33725a83). The report's line saying the copy doesn't match predates that copy.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-046, PR-059) |
| Architecture and boundaries | Outstanding (PR-013, PR-058) |
| Adversarial implementation and verification | Outstanding (PR-044, PR-057) |
| Testing adequacy | Outstanding (PR-035, PR-048 - PR-056, from TR-029 - TR-038) |
| Security and reliability | Outstanding (PR-058, not material under the security lens) |

### Findings

- **PR-013, PR-048 - PR-052, PR-057, MAJOR, open.** PR-048 - PR-052 carry TR-030 - TR-034. PR-048 and PR-056: `closes` accepts a `<who>` placeholder and an agent named as the person. PR-050 and PR-057: an accepted-risk case that ran, or one with a pending `Decides` line, can read `current` or `waived`. PR-051 and PR-052 are missing boundary cases for rules already written. Three of them (PR-048, PR-050, PR-057) are edges of the waiver rule round 006 changed, so `From fixes` counts them.
- **PR-035, PR-044, PR-046, PR-053 - PR-056, PR-058, PR-059, MINOR, open.** Detail in the report.
- **PR-028 - PR-034, PR-036 - PR-043, PR-045, PR-047, fixed.** Fixed by round 006's plan and test plan edits, the ninth session's FR-018 waiver change, and the C42 - C47 and C51 probes.

## Sign-off 2026-12-22T00:47Z

- Signed off: plan.md 7c93303fee572f13316fde4ee2dd75fdd582c535
- Reason: Round 007's six MAJORs (PR-048 - PR-052, PR-057) are applied in plan.md 7c93303f and recorded in plan-review round 005 and testing-review round 007. The waiver rule's input classes and order were probed at fce83378: 21 fail at the planned assertion and 22 pass as guards. No BLOCKER is open, and the maintainer declined round 008.
- Reviewed copy: compared
