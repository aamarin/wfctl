# Plan review scan for #1104

## Review 2026-12-15T14:31Z

- Verdict: unsatisfied
- Reviewed: plan.md 28b65ddf2d14906082458bedd58b94e6488cbe4c, spec.md 33ab26159721ff5191e5388144c82f7dd2ae5af7, design.md 5b8aada5e262a96b147f28f9e90f787a5c2df543, research.md a9d2521bf4cd80ee5f504f984581dca627a5f618, data-model.md 5c9ce8e833b6b5b81baee2c5c18604b3049a6b3d, contracts/question-hold.md 37590073d9430e5b843d15e0ae784e20fc10d96e, quickstart.md 39c14448e675e3bf9af35d56d59e965b9098bf54, test-plan.md eefb15a5c190fc9ed7232729b2a2d99d823381b7, testing-review.md 52cbad6c27ad1d51c2c5ec7dac71957a73cde11e, docs/architecture/question-holds-unattended-run.md cf1ba309986401ce3320aa9bc4b4a9a20fa150c6, docs/architecture/design/1104-prompt-event-marks-replies.md a8a8510681f69df7999910f5781c960b2516c6b6, docs/architecture/autonomous-run-stop-condition.md c3e26b2b1e8113f4f515145d37555af833477ce1, docs/architecture/stop-hook-continues-autonomous-run.md 48c5fe64cb6fb4b70e14654fc7a4abd2f655f59f, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 10 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1104-autocontinue-waits/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-002, PR-003, PR-004, PR-005, PR-006) |
| Testing adequacy | Outstanding (PR-007 to PR-021) |
| Security and reliability | Clear |

### Findings

- **PR-001, MAJOR, open.** `start-session` is never told to phrase a request as a question. Stands until the plan or test plan is changed.
- **PR-002, MAJOR, open.** An agent that quotes the open question records it as a new one. Stands until the plan or test plan is changed.
- **PR-003, MINOR, open.** A second conversation on the branch can open or close the run's question. Stands until the plan or test plan is changed.
- **PR-004, MINOR, open.** The plan doesn't keep the status line on one line. Stands until the plan or test plan is changed.
- **PR-005, MINOR, open.** Cutting a long sentence can remove the question. Stands until the plan or test plan is changed.
- **PR-006, MINOR, open.** A question with markup can crash `wfctl log`. Stands until the plan or test plan is changed.
- **PR-007, BLOCKER, open.** TR-001, No case repeats the open question. Stands until the plan or test plan is changed.
- **PR-008, MAJOR, open.** TR-002, C9 doesn't show that an ordinary reply alone closes the question. Stands until the plan or test plan is changed.
- **PR-009, MAJOR, open.** TR-003, C13 and C17 pass when the new code crashes. Stands until the plan or test plan is changed.
- **PR-010, MAJOR, open.** TR-004, C14 can pass on an empty log. Stands until the plan or test plan is changed.
- **PR-011, MAJOR, open.** TR-005, No case covers `wfctl status --session`. Stands until the plan or test plan is changed.
- **PR-012, MAJOR, open.** TR-006, No case holds rich markup. Stands until the plan or test plan is changed.
- **PR-013, MAJOR, open.** TR-007, Only one of the two edited skills is exercised. Stands until the plan or test plan is changed.
- **PR-014, MAJOR, open.** TR-008, No case covers stray backticks or the other code forms. Stands until the plan or test plan is changed.
- **PR-015, MAJOR, open.** TR-009, Nothing covers a compacted conversation. Stands until the plan or test plan is changed.
- **PR-016, MINOR, open.** TR-010, C7 is marked as failing first, and it won't. Stands until the plan or test plan is changed.
- **PR-017, MINOR, open.** TR-011, C10 doesn't test the 200-character limit at its edge. Stands until the plan or test plan is changed.
- **PR-018, MINOR, open.** TR-012, C16 leaves out two checks the plan relies on. Stands until the plan or test plan is changed.
- **PR-019, MINOR, open.** TR-013, The P9 row cites a case that doesn't cover it. Stands until the plan or test plan is changed.
- **PR-020, MINOR, open.** TR-014, No case ranks the question below the other approvals. Stands until the plan or test plan is changed.
- **PR-021, MINOR, open.** TR-015, The test plan's `Inputs` table leaves out two records. Stands until the plan or test plan is changed.

## Review 2026-12-15T14:36Z

- Verdict: satisfied
- Reviewed: plan.md bfe41cad3381e8992910272a44795b7bb4b43ad2, spec.md 33ab26159721ff5191e5388144c82f7dd2ae5af7, design.md 5b8aada5e262a96b147f28f9e90f787a5c2df543, research.md a9d2521bf4cd80ee5f504f984581dca627a5f618, data-model.md ff50a0f0b24f9e9a4ee757cdeded3d25f543b3dc, contracts/question-hold.md a00ef59ef6d96dccbd1d3ba9ff76e724484ace85, quickstart.md 39c14448e675e3bf9af35d56d59e965b9098bf54, test-plan.md 86a97575b3a21717c049039ab55e1c67f4629d00, testing-review.md 98367f0a5904fc6a6a5cf56a4eb5c1365868c53e, docs/architecture/question-holds-unattended-run.md cf1ba309986401ce3320aa9bc4b4a9a20fa150c6, docs/architecture/design/1104-prompt-event-marks-replies.md a8a8510681f69df7999910f5781c960b2516c6b6, docs/architecture/autonomous-run-stop-condition.md c3e26b2b1e8113f4f515145d37555af833477ce1, docs/architecture/stop-hook-continues-autonomous-run.md 48c5fe64cb6fb4b70e14654fc7a4abd2f655f59f, .specify/memory/constitution.md absent, plan-review.plan.md 28b65ddf2d14906082458bedd58b94e6488cbe4c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 0 · Fixed since the earlier review: 21
- Detail: /home/pfms/wfctl-specs/1104-autocontinue-waits/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-001 fixed) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Resolved (PR-002 to PR-006 fixed) |
| Testing adequacy | Outstanding (PR-022, PR-023) |
| Security and reliability | Clear |

### Findings

- **PR-022, MAJOR, open.** C25 expects a question inside inline code to count, and `spec.md` FR-002 excludes inline code. Stands until test-plan.md is changed.
- **PR-023, MAJOR, open.** C20 can pass with the phrasing rule missing from one of the two skills. Stands until test-plan.md is changed.
- **PR-001, MAJOR, fixed.** `start-session` is never told to phrase a request as a question. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-002, MAJOR, fixed.** An agent that quotes the open question records it as a new one. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-003, MINOR, fixed.** A second conversation on the branch can open or close the run's question. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-004, MINOR, fixed.** The plan doesn't keep the status line on one line. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-005, MINOR, fixed.** Cutting a long sentence can remove the question. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-006, MINOR, fixed.** A question with markup can crash `wfctl log`. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-007, BLOCKER, fixed.** TR-001, No case repeats the open question. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-008, MAJOR, fixed.** TR-002, C9 doesn't show that an ordinary reply alone closes the question. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-009, MAJOR, fixed.** TR-003, C13 and C17 pass when the new code crashes. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-010, MAJOR, fixed.** TR-004, C14 can pass on an empty log. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-011, MAJOR, fixed.** TR-005, No case covers `wfctl status --session`. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-012, MAJOR, fixed.** TR-006, No case holds rich markup. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-013, MAJOR, fixed.** TR-007, Only one of the two edited skills is exercised. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-014, MAJOR, fixed.** TR-008, No case covers stray backticks or the other code forms. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-015, MAJOR, fixed.** TR-009, Nothing covers a compacted conversation. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-016, MINOR, fixed.** TR-010, C7 is marked as failing first, and it won't. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-017, MINOR, fixed.** TR-011, C10 doesn't test the 200-character limit at its edge. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-018, MINOR, fixed.** TR-012, C16 leaves out two checks the plan relies on. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-019, MINOR, fixed.** TR-013, The P9 row cites a case that doesn't cover it. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-020, MINOR, fixed.** TR-014, No case ranks the question below the other approvals. Fixed by the changes to plan.md, the contract, and test-plan.md.
- **PR-021, MINOR, fixed.** TR-015, The test plan's `Inputs` table leaves out two records. Fixed by the changes to plan.md, the contract, and test-plan.md.

## Review 2026-12-15T15:00Z

- Verdict: satisfied
- Reviewed: plan.md bfe41cad3381e8992910272a44795b7bb4b43ad2, spec.md 33ab26159721ff5191e5388144c82f7dd2ae5af7, design.md 5b8aada5e262a96b147f28f9e90f787a5c2df543, research.md a9d2521bf4cd80ee5f504f984581dca627a5f618, data-model.md ff50a0f0b24f9e9a4ee757cdeded3d25f543b3dc, contracts/question-hold.md a00ef59ef6d96dccbd1d3ba9ff76e724484ace85, quickstart.md 39c14448e675e3bf9af35d56d59e965b9098bf54, test-plan.md b731515ea3c8cb8c929a52627cf27223b3cc20f8, testing-review.md 945c57141096e533ee8bcd1e30f20cce71fe8574, docs/architecture/question-holds-unattended-run.md cf1ba309986401ce3320aa9bc4b4a9a20fa150c6, docs/architecture/design/1104-prompt-event-marks-replies.md a8a8510681f69df7999910f5781c960b2516c6b6, docs/architecture/autonomous-run-stop-condition.md c3e26b2b1e8113f4f515145d37555af833477ce1, docs/architecture/stop-hook-continues-autonomous-run.md 48c5fe64cb6fb4b70e14654fc7a4abd2f655f59f, .specify/memory/constitution.md absent, plan-review.plan.md bfe41cad3381e8992910272a44795b7bb4b43ad2 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 0 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/1104-autocontinue-waits/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Resolved (PR-022, PR-023 fixed) |
| Security and reliability | Clear |

### Findings

- **PR-022, MAJOR, fixed.** C25 now uses an unpaired backtick and two stray backticks in separate paragraphs, which Design 1 keeps as text.
- **PR-023, MAJOR, fixed.** C20 now checks the phrasing rule once under each skill, and in each installed `SKILL.md`.
- No new finding. The test plan was re-read in full, and plan.md is unchanged.
