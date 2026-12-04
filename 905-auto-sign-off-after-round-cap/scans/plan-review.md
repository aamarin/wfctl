# Plan review scan for #905

## Review 2026-12-04T23:06Z

- Verdict: unsatisfied
- Reviewed: plan.md 12c84d1f3090848abfa0b906ec4679b129fed190, spec.md 118fc2d0662efae40dc22be7dd6d652906cd0790, .specify/memory/constitution.md absent, design.md 05fd772fd208f04efc324e481b0837080b74a7f7, docs/architecture/agent-signs-off-at-round-cap.md 592bc78812d148cd1c3fcdf1ef0b51e91880fca8, docs/architecture/design/905-agent-sign-off-own-file.md bad9b13fe81224bef142a400c1aebb594e501b53, research.md 030effec49bcd2a4fa5ed4a0c2cbc94355e4720a, data-model.md cc08b66874ed87497c0a6b2afebb409532c66912, quickstart.md 2694ae68902cc62f34bcc0e18e7db5b7b0446727, contracts/cli.md 3bbc9f3d369d5f08dad007296f3bd0fd8cec256d, test-plan.md 547ebed0d2f01a18cd90b232cc0e3fcde31af9c6
- Review type: full (no earlier report)
- Open: BLOCKER 2 · MAJOR 4 · MINOR 3 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/905-auto-sign-off-after-round-cap/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-008) |
| Requirements and traceability | Outstanding (PR-001, PR-009) |
| Architecture and boundaries | Outstanding (PR-004, PR-007) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-003, PR-006, PR-008) |
| Security and reliability | Outstanding (PR-001, PR-002, PR-005) |

### Findings

- **PR-001, BLOCKER, open.** `spec.md §FR-003` and contract check 9 read blockers only from owing groups, so an unfixed security finding in a group that reviewed the tip passes, against the record's check 4 and I1.
- **PR-002, BLOCKER, open.** `review sign-off` reads coverage through `coverage_from_state`, which would include the agent's tip, so a person can't sign off on that tip and the record's recovery path closes.
- **PR-003, MAJOR, open.** A failed note write after the agent's state file is written has no retry, since check 5 refuses the rerun.
- **PR-004, MAJOR, open.** Research R4 keys the `Severity:` rule to the `reviewing-security` skill rather than the `security` group.
- **PR-005, MAJOR, open.** The plan leaves out `_refuse_unprotected`, which `arch agent-accept` calls.
- **PR-006, MAJOR, open.** The local round count and CI's recount can disagree for rounds tallied on another branch and for withheld notes.
- **PR-007, MINOR, open.** The cap's source in the notes reader, which lines start a recount window, the first-group test's treatment of the agent tip, and the nothing-owed exit's place are unpinned.
- **PR-008, MINOR, open.** Test plan gaps: FR-005, FR-010, FR-016 and the nothing-owed exit have no case, O15 contradicts the clarification, O19's reused test reads another line, C15 and C16 pass before the change.
- **PR-009, MINOR, open.** `review start`'s cap refusal still says to ask the user under auto-approve.

## Review 2026-12-04T23:13Z

- Verdict: satisfied
- Reviewed: plan.md c3e1f7e6e3432ec1cb6923cfd5fc9e5dcb67ba8a, spec.md 7cdfd23c54617bdf867f6a33c331a5dd6a8c1a16, .specify/memory/constitution.md absent, design.md 05fd772fd208f04efc324e481b0837080b74a7f7, docs/architecture/agent-signs-off-at-round-cap.md 592bc78812d148cd1c3fcdf1ef0b51e91880fca8, docs/architecture/design/905-agent-sign-off-own-file.md 79a4fe4ba1924428186755eca38813f020aed72d, research.md 83c959e0b6d5e9be246909d54b0b7d2b3d3aa6ed, data-model.md cc08b66874ed87497c0a6b2afebb409532c66912, quickstart.md 2694ae68902cc62f34bcc0e18e7db5b7b0446727, contracts/cli.md 93c362f309454951384115ea314a6c0689830a1d, test-plan.md ee6c210c83b255fa811a1140bcd686c7bd550fff, plan-review.plan.md 12c84d1f3090848abfa0b906ec4679b129fed190 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/905-auto-sign-off-after-round-cap/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-001 fixed) |
| Requirements and traceability | Resolved (PR-001, PR-009 fixed) |
| Architecture and boundaries | Outstanding (PR-010) |
| Adversarial implementation and verification | Outstanding (PR-008) |
| Security and reliability | Resolved (PR-001, PR-002, PR-005 fixed) |

### Findings

- **PR-001, BLOCKER, fixed.** FR-003, research R4 and contract row 10 read every required group's last completed run, and C5b covers a group that owes nothing.
- **PR-002, BLOCKER, fixed.** FR-017 and research R3a have `review sign-off` read coverage without the agent's tip, with C25.
- **PR-003, MAJOR, fixed.** Research R3b and the contract's repair row, with C26.
- **PR-004, MAJOR, fixed.** FR-004 and research R4 apply the `Severity:` rule to the group named `security` whatever its skill, with C6b.
- **PR-005, MAJOR, fixed.** FR-019 and contract row 0 call `_refuse_unprotected`, with C27.
- **PR-006, MAJOR, fixed.** FR-020 runs CI's recount locally first, with C28.
- **PR-007, MINOR, fixed.** Research R3 pins the cap's source, the window lines, the first-group rule, and the nothing-owed exit.
- **PR-008, MINOR, open.** No case checks that the `--help` text names `wfctl review sign-off` (FR-016).
- **PR-009, MINOR, fixed.** FR-021 and research R4b, with C29.
- **PR-010, MINOR, open.** Research R3 doesn't say which groups the recount in `coverage_from_notes` checks, and `unlisted` calls it with one stand-in group, so it can count an agent tip CI wouldn't.
