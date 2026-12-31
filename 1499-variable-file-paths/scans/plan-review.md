# Plan review scan for #1499

## Review 2026-12-30T23:50Z

- Verdict: unsatisfied
- Reviewed: plan.md 019b283f697acb50a520b3bc9be84433e55066f8, spec.md d722254c3d4af223635524102152974975820fe9, .specify/memory/constitution.md absent, design.md dc2887ab52fe54b2bc2c36372c1cef2966715e14, agreed-scope.md 9fd3f206ba729b5bc7882161385365abfd4dc0a4, research.md 910567696e19cd33f9c0dfa4bb55a54666167eb8, test-plan.md (planned part) 5efe3bc82968b70fe9c42de49f5cfb82f49f09e3, testing-review.md 8d8c676ce162d063fc8cb959d3959b18ae31073d, docs/architecture/guard-reads-fixed-file-names.md 2ea9b7b4e953e6b3afadccebeeb44e9e25ec7237, docs/architecture/prompt-approves-person-commands.md 372e5138f9bd82269b54132c62cf613f82a65b49, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, AGENTS.md af5bb50e838e010074defd75deba30b55ac060e9, wfctl/_review_gate.py 5d87b8b68f523a4555fd4c0f453edfdc58a550c1
- Review type: full
- Open: BLOCKER 2 · MAJOR 4 · MINOR 4 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1499-variable-file-paths/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001) |
| Architecture and boundaries | Outstanding (PR-009, PR-010) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-009) |
| Testing adequacy | Outstanding (PR-001 - PR-008) |
| Security and reliability | Outstanding (PR-001, PR-009) |

### Findings

- **PR-001, BLOCKER, open.** `plan.md § The condition` keeps its flag for one command, so a separator inside a substitution clears it. Stands because the smallest fixes leave at least 47 of the 68 harmless commands refused, over the 42 in `spec.md § SC-001`. Waits on the maintainer.
- **PR-009, BLOCKER, open.** The design lets through a redirect to a variable path, which isn't under "Accepts" in the accepted record. Stands because only the user decides which forms the guard gives up. Waits on the maintainer.
- **PR-002, MAJOR, open.** `test-plan.md § Failure families` says a new command starts fresh, and no case shows it. Stands because the answer depends on PR-001.
- **PR-003, MAJOR, open.** No case shows that the characters in `spec.md § FR-001` are let through. Stands because a pattern that leaves some out would pass every test.
- **PR-004, MAJOR, open.** The near misses that name wfctl can pass because of another condition. Stands because C6 doesn't say which program reads the paths.
- **PR-005, MAJOR, open.** One case varies how the word starts. Stands because `$@/a.txt` and `x$K/a.txt` have no row.
- **PR-006, MINOR, open.** `spec.md § FR-001` and `plan.md § The helper` disagree on `$K//a.txt`.
- **PR-007, MINOR, open.** C3 and C6 don't say which refusal they expect.
- **PR-008, MINOR, open.** C14 doesn't list each simpler form, or say how it keeps the installed wfctl out of reach.
- **PR-010, MINOR, open.** `plan.md § Validation` doesn't name the folders and the worktree the measurement needs.

## Review 2026-12-31T13:48Z

- Verdict: unsatisfied
- Reviewed: plan.md a4c0c6decc6b7cf4575bc09a574d9c4b5bafdc92, spec.md 41c4c3fff32ccc0c195f031ca84f9d6e54944cf9, .specify/memory/constitution.md absent, design.md 07f6b711197136d89b5b4ac8d08ef5fd83aa5330, agreed-scope.md 9fd3f206ba729b5bc7882161385365abfd4dc0a4, research.md 529f40f4bfec61fe56a70deb2e35c433fa19cc89, test-plan.md (planned part) 8ea6c64e94aa3e029f86148bd86c465941a2e8f7, testing-review.md ef5761be349d8baca9aef2cd7a134cd25755b0d5, docs/architecture/guard-skips-fixed-file-paths.md a7dceb9eccdeacb8769d3a01e092b3efbe2c3e01, docs/architecture/guard-reads-fixed-file-names.md 2ea9b7b4e953e6b3afadccebeeb44e9e25ec7237, docs/architecture/prompt-approves-person-commands.md 372e5138f9bd82269b54132c62cf613f82a65b49, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, AGENTS.md af5bb50e838e010074defd75deba30b55ac060e9, wfctl/_review_gate.py 5d87b8b68f523a4555fd4c0f453edfdc58a550c1, wfctl/guard/_guard.py 94dc4f38fc8d7dd09aa764de692cbc1cb881eed3, wfctl/guard/_hook.py 22e00b0f00e101cb5c020754ab6c1bb81af0c297, plan-review.plan.md 019b283f697acb50a520b3bc9be84433e55066f8 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 5 · MINOR 5 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/1499-variable-file-paths/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-012, PR-013) |
| Architecture and boundaries | Outstanding (PR-011, PR-021) |
| Adversarial implementation and verification | Outstanding (PR-011, PR-012, PR-013) |
| Testing adequacy | Outstanding (PR-014 - PR-020) |
| Security and reliability | Outstanding (PR-011, PR-012) |

### Findings

- **PR-011, BLOCKER, open.** The condition misses a redirect written against the word before it, such as `arch> $K/log`. Stands because the record says a redirect to such a path stays refused, and four forms of it reached a stand-in in bash.
- **PR-012, MAJOR, open.** The guard doesn't recognize some substitutions and shells, such as `${ ...; }` and `| setsid sh`. Stands because the record promises to keep refusing them and doesn't list them under "Accepts".
- **PR-013, MAJOR, open.** Once a long list is allowed, the worktree check reads it in quadratic time. Stands because `spec.md § FR-008` and `§ SC-005` cover the whole guard, and 2,000 paths take about 3.5 s of CPU.
- **PR-014, MAJOR, open.** No case holds a variable path in text the guard can't split. Such text never reaches the condition, so only the test is missing.
- **PR-015, MAJOR, open.** C7 can pass on a saved set that's empty or only partly read.
- **PR-016, MAJOR, open.** No case holds one long path. The trial stays linear on one, so only the test is missing.
- **PR-017, MINOR, open.** C14 leaves some variables, a folder, and the base commit unstated.
- **PR-018, MINOR, open.** C17 has no redirect attached to its target, such as `>$K/log`.
- **PR-019, MINOR, open.** No case holds a path inside a quoted script.
- **PR-020, MINOR, open.** The counts in C1 and C3 don't catch a reworded form.
- **PR-021, MINOR, open.** The saved scoring script can't find the baseline in its own folder.
- **PR-001 - PR-010, fixed.** The stricter rule fixed PR-001 and PR-009. The edits to `spec.md`, `research.md`, `plan.md`, and `test-plan.md` fixed the rest.
