# Testing review: Session briefing says what matters

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 505fa6d68ec0536fc1724ce89eb42c31f15da90a | test plan |
| design.md | 2349926aeaf1eac0b5ab494d2b33b367954c4468 | design |
| spec.md | 434ac84cc9532768b1f82a3099968eb5c0f84ccf | requirements |
| plan.md | cd7543eb3a3f02883dd46e7adf3e68cd0c1b1d5a | plan |
| research.md | 71d29259c4a85a3184685d5d046384cf0dd9419e | research |
| data-model.md | 171b55f3eb82a547e30677642b703d539bd468df | data model |
| quickstart.md | d7cdd4a8bf92e5928b2076222421621dd635d226 | walkthrough script |
| contracts/in-flight-notice.md | b9c6bd23fdf64a90a4bd980daf4ca1f466e133b4 | contract |
| agreed-scope.md | d131b956633aef1e1f232c89a5b0e81192bfcc24 | issue scope |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk, including the changed `plan.md` row.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 93e852ae00ad318533c1c5a435e33b6191dc9897
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: O2, C3
- Evidence: test-plan.md § Cases C3 now checks step 7, each of the two route items found by its opening ("unless it's an open question"), and the "Before you ask" bullet. O2's outcome names all three.
- Why it matters: it was that C3 could pass with the route items still quoting a first action that waits on the user.
- Response: fixed by the C3 and O2 edit in the planned part.

### TR-002 · MAJOR · fixed

- About: O7, C8
- Evidence: test-plan.md § Obligations O7 now carries SC-001's length bound and the kept limit. § Cases C8's fixture holds two limits, one bearing on the next action.
- Why it matters: it was that a briefing that dropped the limit or ran long passed C8.
- Response: fixed by the O7 and C8 edit.

### TR-003 · MAJOR · fixed

- About: O14, P1, P4
- Evidence: test-plan.md § Obligations O14 now lists the step, the reference test, the rationale, the record, the notice, #1209, and the spec, with cases C1, C2, C4, C5, C6, C11, C12.
- Why it matters: it was that a reworded rule in an unread place passed SC-004.
- Response: fixed by the O14 edit.

### TR-004 · MAJOR · fixed

- About: O12, E1
- Evidence: the first report read test-plan.md § Obligations O12 `withdrawn` beside § Escalations E1 "Held: O12 stays escalated". `plan-contract.md` (near line 207) says an answered entry is left as it is and the answer goes under `Open clarifications`, so the pair is the contract's shape. The round record cites it as the rejection's check.
- Why it matters: it was that a reader couldn't tell whether O12 still needs a person.
- Response: the reviewer reads the pair as consistent. The maintainer still confirms at the PR that the 2026-12-15 decision covers this delivery. Decides: maintainer.

### TR-005 · MINOR · open

- About: O9, FR-009, Edge Cases
- Evidence: test-plan.md § Obligations O9 still covers only the permission rule. FR-009's other rules, Story 3 scenario 3's behavior, and the two Edge Cases (`in-flight-unfilled` unchanged, a question with In Flight empty) still have no obligation. The round record gives it no disposition.
- Why it matters: existing tests probably cover most of these, but the plan doesn't say so, so a rewrite of step 7 could drop one with nothing named to catch it.
- Response: add a `reused` obligation naming `test_step_eight_keeps_each_rule_beside_its_condition` and `test_a_hook_does_not_end_the_wait_for_an_answer` for FR-009, and a C8 variant with In Flight empty and a question as the first action.

## Disagreements

TR-004: the first report called the withdrawn disposition and the Held line inconsistent. The plan contract says to leave an answered entry as it is, so this report reads them as the contract's shape.
