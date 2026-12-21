# Plan review scan for #1038

## Review 2026-12-21T14:55Z

- Verdict: satisfied
- Reviewed: plan.md 9abca6ae021e7470a7110d463cb2490e8a85a3dc, spec.md ddce62684025145182d8cc8a94b2323969006caf, .specify/memory/constitution.md absent, design.md f9801261eed441abd389c4e517a91ad2bc8461db, docs/architecture/measurement-evidence-kept-with-specs.md 8a348633aeb9eca73ea520cfd3fbca0ee3d377b5, research.md c102a3f195ee6058f0b613a2234d7f0ea094ef41, data-model.md 11b05ad59bc259400221ac4364f92f8f2b9683e2, contracts/cli-and-report.md 19bd005d40ef5a4d6bfa2562b1e417fd26a8ea79, quickstart.md 15bf9dcc38ec5351ec81fe75557e6891378c27f7, agreed-scope.md 7ac37aa7781d53c3c1e5ed5b3287496d01ebceab, test-plan.md (planned part) 9cad9449d9607a7ab24e4bd0a832d356816bf84c, testing-review.md 24c4a4749862598bb5fb5e8fd3b0d66d4e64bb3e
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 13 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1038-delivery-measurements/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-015, PR-017, PR-018, PR-020, PR-021, PR-022) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-016, PR-019, PR-023) |
| Testing adequacy | Outstanding (PR-001 - PR-014, carried from TR-002, TR-003, TR-008 - TR-019) |
| Security and reliability | Clear (reliability: the lock serializes saves and a stop between the two writes leaves the round unknown; security: a hand-planted event changes only measurement figures, which no gate reads) |

### Findings

- **PR-001 - PR-009, MAJOR, open.** Carried from testing review TR-002, TR-003, and TR-008 - TR-014: cases missing or not asserting what their obligations state, such as reason codes, unknown round counts, an end-to-end save-and-confirm case, and a round with no `recorded_at`. Each stands on its `test-plan.md` evidence.
- **PR-010 - PR-014, MINOR, open.** Carried from TR-015 - TR-019.
- **PR-015, MAJOR, open.** The plan doesn't say which existing summary figures (`findings.groups`, `findings.effort`, `findings.security`) count only confirmed records. Stands because `_summary.py` `_findings` reads every finding.
- **PR-016, MAJOR, open.** A confirmed plan pass in a shared folder still takes `from_fixes`, `reason`, `inputs`, `due`, and dispositions placed by time. Stands because FR-004 says timing never confirms anything.
- **PR-017, MAJOR, open.** FR-018 and the contract fall back to an earlier measured run, while research R6, O24, and C20 report unknown. Stands because the two rules give different costs.
- **PR-018, MAJOR, open.** The ownership block doesn't define which reviews and rounds it counts. Stands on spec FR-006 and data-model.md.
- **PR-019 - PR-023, MINOR, open.** The events the ownership step reads, the "say so" wording for an unmarked summary, four evidence gaps missing from G1 - G7, E1's stale `Held` line, and quickstart's test file.

## Review 2026-12-21T15:06Z

- Verdict: satisfied
- Reviewed: plan.md b79a9bb591362003cadcd3d1b675fe08eb9f1914, spec.md ddce62684025145182d8cc8a94b2323969006caf, .specify/memory/constitution.md absent, design.md f9801261eed441abd389c4e517a91ad2bc8461db, docs/architecture/measurement-evidence-kept-with-specs.md 8a348633aeb9eca73ea520cfd3fbca0ee3d377b5, research.md c102a3f195ee6058f0b613a2234d7f0ea094ef41, data-model.md 11b05ad59bc259400221ac4364f92f8f2b9683e2, contracts/cli-and-report.md 19bd005d40ef5a4d6bfa2562b1e417fd26a8ea79, quickstart.md 15bf9dcc38ec5351ec81fe75557e6891378c27f7, agreed-scope.md 7ac37aa7781d53c3c1e5ed5b3287496d01ebceab, test-plan.md (planned part) 93dab143b5674ef0fad750dcbe8cb937ff4ad3a2, testing-review.md cba2ed25a81651ffb8c12e3329c49f3a981e5516, plan-review.plan.md 9abca6ae021e7470a7110d463cb2490e8a85a3dc (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 13 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/1038-delivery-measurements/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-020, PR-021, PR-022, PR-031) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-019, PR-023, PR-029, PR-030) |
| Testing adequacy | Outstanding (PR-010 - PR-014, PR-024 - PR-028, carried from TR-015 - TR-024) |
| Security and reliability | Clear (unchanged from the earlier review) |

### Findings

- **PR-001 - PR-009, MAJOR, fixed.** Their testing review findings are fixed in the test plan.
- **PR-015 - PR-018, MAJOR, fixed.** Fixed by plan.md, "Rules settled by the first plan review".
- **PR-024 - PR-027, MAJOR, open.** Carried from TR-020 - TR-023: the ownership block's counts with a review group run, security findings in an unknown round, a results-unknown pass's `method` and `inputs`, and where a round's mark sits.
- **PR-029, MAJOR, open.** The PR-016 rule leaves the summary with no per-round entry, so no field carries a round's mark and the report's round table comes out empty in a shared folder. Caused by the fix for PR-016.
- **PR-010 - PR-014, PR-019 - PR-023, PR-028, PR-030, PR-031, MINOR, open.**

## Review 2026-12-21T15:16Z

- Verdict: unsatisfied
- Reviewed: plan.md 735b7ec92e5e78d85ec0b8b7abc6c2f7cc0dbc58, spec.md ddce62684025145182d8cc8a94b2323969006caf, .specify/memory/constitution.md absent, design.md f9801261eed441abd389c4e517a91ad2bc8461db, docs/architecture/measurement-evidence-kept-with-specs.md 8a348633aeb9eca73ea520cfd3fbca0ee3d377b5, research.md c102a3f195ee6058f0b613a2234d7f0ea094ef41, data-model.md 11b05ad59bc259400221ac4364f92f8f2b9683e2, contracts/cli-and-report.md 19bd005d40ef5a4d6bfa2562b1e417fd26a8ea79, quickstart.md 15bf9dcc38ec5351ec81fe75557e6891378c27f7, agreed-scope.md 7ac37aa7781d53c3c1e5ed5b3287496d01ebceab, test-plan.md (planned part) b02f5a98d7d03ecd20d48382f551483a6e890322, testing-review.md 82008f2bd0c6ca6f670041bb8b910105cf79479a, plan-review.plan.md b79a9bb591362003cadcd3d1b675fe08eb9f1914 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 3 · MINOR 13 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1038-delivery-measurements/plan-review.md
- Reason: correction
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-020, PR-021, PR-022, PR-031, PR-037) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-019, PR-023) |
| Testing adequacy | Outstanding (PR-032 BLOCKER, PR-033 - PR-035, PR-010 - PR-014, PR-036, carried from TR-015 - TR-019, TR-025 - TR-029) |
| Security and reliability | Clear (unchanged from the earlier review) |

### Findings

- **PR-032, BLOCKER, open.** Carried from TR-025: C18 counts a `code` run that never completed as a confirmed review, which no input states, and leaves out the unfinished pass the PR-018 rule names. Caused by the fix for PR-024.
- **PR-033 - PR-035, MAJOR, open.** Carried from TR-026 - TR-028: `findings.security` in a confirmed round, a testing pass's `dispositions` in a shared folder, and the "Review rounds" table. Each comes from a rule added in the earlier corrections.
- **PR-024 - PR-030, fixed.** By the test plan's round-two refinement, the `rounds` list, and the unknown-field shape.
- **PR-010 - PR-014, PR-019 - PR-023, PR-031, PR-036, PR-037, MINOR, open.**

## Sign-off 2026-12-21T15:44Z

- Signed off: plan.md 47b2b94afbbe0b17fa1d118aab26f8af915bb614
- Reason: Three capped review rounds; one cleanup pass moved the plan's rules into data-model.md and fixed the last test plan findings, instead of a fourth round
- Reviewed copy: compared

## Review 2026-12-21T16:04Z

- Verdict: satisfied
- Reviewed: plan.md 47b2b94afbbe0b17fa1d118aab26f8af915bb614, spec.md ddce62684025145182d8cc8a94b2323969006caf, .specify/memory/constitution.md absent, design.md f9801261eed441abd389c4e517a91ad2bc8461db, docs/architecture/measurement-evidence-kept-with-specs.md 8a348633aeb9eca73ea520cfd3fbca0ee3d377b5, research.md cae7c213c1fe6c93e3854d2b525a9bd62cc3fd94, data-model.md a49eeebba7a23d2faabfe991cf5a7fdcaac47a0a, contracts/cli-and-report.md e01592b9e197f8694e8bc2db2e78e80ac136ec2f, quickstart.md 15bf9dcc38ec5351ec81fe75557e6891378c27f7, agreed-scope.md 7ac37aa7781d53c3c1e5ed5b3287496d01ebceab, test-plan.md (planned part) c853285c27b1dcc20fe0da66b2c1bc2289bbad19, testing-review.md aaa74c2b2d46d025d3d2948df0a192f1e31bb513, plan-review.plan.md 735b7ec92e5e78d85ec0b8b7abc6c2f7cc0dbc58 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 12 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1038-delivery-measurements/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-020, PR-021, PR-022, PR-039) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-019, PR-023) |
| Testing adequacy | Outstanding (PR-010 - PR-014, PR-038, carried from TR-015 - TR-019 and TR-030) |
| Security and reliability | Clear (unchanged from the earlier review) |

### Findings

- **PR-031 - PR-037, fixed.** PR-031 by `data-model.md` stating each counting rule once, PR-032 - PR-036 with their testing review findings TR-025 - TR-029, and PR-037 by the plan naming the `rounds` list.
- **PR-010 - PR-014, PR-038, MINOR, open.** Carried from the testing review: the event's extra fields, a source missing from `Inputs`, a withdrawn case and private details in the C6 evidence row, the completion criteria, test names, and an own folder's `shared: false` and equal-ended ranges.
- **PR-019 - PR-023, PR-039, MINOR, open.** The event list the ownership step reads, the schema 1 cost line, evidence gaps beyond G1 - G7, E1 still shown as held, the quickstart's test file for C18, and the findings range's unknown count.
