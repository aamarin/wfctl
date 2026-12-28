# Plan review scan for #1384

## Review 2026-12-28T02:52Z

- Verdict: unsatisfied
- Reviewed: spec.md 01f027d530b04b58da8513e59cccb653d8b9141e, plan.md 49424c816685f102576342b4eb44a8c17b5b438d, design.md 2f67fa2c4bfe0552b5859f28ae0061caf01e1201, research.md ed59f6b4472bf32543413fe4dfd0b2144e296f14, data-model.md 00aeacdb769f9af98b8a96c5a91dd3ab8ae72c70, quickstart.md 01405949d3b47996fd286e35d3784a4207a9a93e, contracts/cli.md e8b1c6c7609c3e807167549f8f3202b13d71857d, test-plan.md (planned part) 3784af406330067d91f568aebf0ad00b13e3c962, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 4 · MAJOR 12 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1384-publish-selected-measurements/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-018) |
| Architecture and boundaries | Outstanding (PR-017, PR-018, PR-022) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-016, PR-020, PR-021, PR-023) |
| Testing adequacy | Outstanding (PR-001 to PR-014) |
| Security and reliability | Outstanding (PR-001, PR-003, PR-019) |

### Findings

- **PR-001 to PR-004, BLOCKER, open.** Carried from TR-001 to TR-004. The cases don't cover a second spelling of a remote, a tracked measurement with an edit, the copies into `unsaved/`, or measuring during the work.
- **PR-005 to PR-012, MAJOR, open.** Carried from TR-005 to TR-012, all about cases that could pass on wrong code.
- **PR-015, MAJOR, open.** A failed measurement stops the removal before the other files are saved.
- **PR-016, MAJOR, open.** Files the private repository ignores read as sent.
- **PR-017, MAJOR, open.** Two checkouts with one folder name and one branch name mix their records.
- **PR-018, MAJOR, open.** The setting accepts the state repository.
- **PR-013, PR-014, PR-019 to PR-023, MINOR, open.** Bounded gaps in the redaction case, the exit codes, the commit check, the refusal message, the second sync, the file names, and an unknown branch.

## Review 2026-12-28T03:02Z

- Verdict: satisfied
- Reviewed: spec.md 6891c4653401d80e9fa5d5c68095893767899b91, plan.md 90c5672f3c2a35e8ac85472b184b4acc70b1c2dd, design.md 2f67fa2c4bfe0552b5859f28ae0061caf01e1201, research.md 9476c206e7d67c125b5594030ab2f0a0b33ee9a6, data-model.md 6cd2f560fad6d5915de072e1899e7cc4b7366bb0, quickstart.md 01405949d3b47996fd286e35d3784a4207a9a93e, contracts/cli.md daa39d7da3e7793e94130fd985dc14260ce18c5a, test-plan.md (planned part) e98532e141282be1fc3e8401989bcf48335b231b, .specify/memory/constitution.md absent
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 6 · Fixed since the earlier review: 23
- Detail: /home/pfms/wfctl-specs/1384-publish-selected-measurements/plan-review.md
- Reason: correction
- From fixes: 5

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-026) |
| Architecture and boundaries | Outstanding (PR-030) |
| Adversarial implementation and verification | Outstanding (PR-027, PR-028, PR-029, PR-031) |
| Testing adequacy | Outstanding (PR-024, PR-025) |
| Security and reliability | Outstanding (PR-026) |

### Findings

- **PR-001 to PR-023, fixed.** The plan, the contract, and the test plan now cover each one.
- **PR-024, MAJOR, open.** Carried from TR-015. No case runs a sync after a failed push.
- **PR-027, MAJOR, open.** Two stops print the command that removes the worktree before the other files are saved.
- **PR-025, PR-026, PR-028 to PR-031, MINOR, open.** Carried from TR-016, then older measurements in `unsaved/`, a stop that hides the failed measurement, the recovery for a removed branch, how the sync learns the state repository, and a file already in `left-out-measurements/`.
- PR-027 to PR-031 came from fixes to the earlier findings.

## Review 2026-12-28T03:09Z

- Verdict: satisfied
- Reviewed: spec.md 6891c4653401d80e9fa5d5c68095893767899b91, plan.md 80d2e46e5a576747667a6ed03e86054c00becca1, design.md 2f67fa2c4bfe0552b5859f28ae0061caf01e1201, research.md 9476c206e7d67c125b5594030ab2f0a0b33ee9a6, data-model.md 25c396964e398513820309d0d74365eea500eae2, quickstart.md 01405949d3b47996fd286e35d3784a4207a9a93e, contracts/cli.md 6814caf5dffc35b845bad5e1787aa59dbbaa56f5, test-plan.md (planned part) 356d4b56479f88c79c9d394924273909f45d2270, .specify/memory/constitution.md absent
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 3 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/1384-publish-selected-measurements/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-033, PR-034) |
| Testing adequacy | Outstanding (PR-032) |
| Security and reliability | Clear |

### Findings

- **PR-001 to PR-031, fixed.** The plan, the contract, and the test plan now cover each one.
- **PR-032, MINOR, open.** Carried from TR-017. No case covers a spec folder inside the worktree when both the hook and the measurement fail.
- **PR-033, MINOR, open.** The printed `wfctl store specs --overwrite` names no folder, so it saves nothing when it's run from the `main` checkout.
- **PR-034, MINOR, open.** The message for a measurement in an unpushed state commit gives no way to clear it.
