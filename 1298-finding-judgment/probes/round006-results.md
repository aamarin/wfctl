# Round 006 probe results (PR-031, TR-025)

These probes ran on 2026-12-21 at fce83378, before plan review round 007. Each test in `test_probe_round006_1298.py` asserts the planned behavior, and its rows are in `rows_1298.json` under `C42/` to `C51/`. Every row there is marked `needs_source`, so `test_rows_1298.py` skips it. The run had 13 failures and 3 passes.

## Expected and observed

| Case | Test | Expected today | Observed today | Attributable |
| --- | --- | --- | --- | --- |
| C42 | a round leaving an open MINOR and MAJOR unassessed, plan review | recorded, no refusal | recorded (`DID NOT RAISE`) | yes, the missing materiality refusal |
| C42 | the same, testing review | recorded, no refusal | recorded (`DID NOT RAISE`) | yes |
| C42 | only the BLOCKER left out | recorded | recorded (passes) | yes, a BLOCKER needs no materiality today or planned |
| C42 | a first round `applied` row with no `material` | recorded, no refusal | recorded (`DID NOT RAISE`) | yes, after the fixture change in result 1 |
| C43 | a materiality-only row is stored and reads undecided | refused for its missing disposition | refused: `PR-002 needs disposition as text` | yes, the row shape doesn't exist yet |
| C43 | the same row in a code review table | refused, with today's message | refused: `code/001/c1/1 needs disposition as text` | yes, but only the message is missing (result 2) |
| C44 | an unchanged finding carries its `material` | round 002 stored with no `material` | `KeyError: 'material'` | yes, nothing carries `material` |
| C44 | a changed finding needs `material` again | recorded, no refusal | recorded (`DID NOT RAISE`) | yes |
| C44 | a fix with no `material` carries the earlier value | stored with no `material` | `KeyError: 'material'` | yes, after the fixture change in result 1 |
| C45 | a security finding stores no `material_of`, and round 002 needs `material` | the first half passes, and round 002 is recorded | first half passes, then `DID NOT RAISE` | yes |
| C45 | a row giving `material_of` | refused as an unknown field | refused as an unknown field (passes) | not a failing-first case (result 3) |
| C46 | C75's table is refused naming PR-006 and PR-007 | recorded, no refusal | recorded (`DID NOT RAISE`) | yes, and C75's three `applied` rows pass today's doc-fix rule |
| C47 | the recorded round names each undecided finding | refused for the materiality-only rows | refused: `PR-002 needs disposition as text` | depends on C43 (result 4) |
| C47 | the refusal names both findings | recorded, with no finding named | `✓ recorded 3 findings ... 3 undecided`, no IDs | yes |
| C51 | `withhold` leaves only kept keys | `material_of` left behind | `{'material_of'}` left behind | yes, PR-041's defect |
| C51 | `decision_fields` leaves only kept keys | passes | passes | not a failing-first case (result 3) |

## Unexpected results

1. The first run of C42's `applied` test and C44's carried-fix test failed at the wrong step. Today's doc-fix rule refused each fix with "no row in plan-review.md gives the plan.md that was reviewed", because the probe's report didn't name the plan it read. The tests now write the report through `review_of_plan`, as `tests/test_rounds_materiality.py` does, and fail where planned. C42 in `test-plan.md` says the fix "cites the plan's new identity" but didn't say the report must name the old one. C42 and C44 in `test-plan.md` now say so. C44's round 001 row is also a `rejected` row with `material`, so its failure can't come from C43's row shape.
2. C43's code review half already refuses the row, so the case can fail first only on its message. The planned message from `contracts/finding-table.md` is the only new behavior there.
3. Two tests pass today. C45's `material_of` row is already refused as an unknown field, since no row field has that name. C51's `decision_fields` half already drops every withheld name. Both are guards against a later change, and neither shows a defect today. That matches C51's own description, since `tests/test_findings_judgment.py` holds its failing `withhold` half.
4. C47's recorded-round test can't fail on its own defect until C43's row shape exists, since the round it prints is C43's. Its refusal test fails on its own.
5. The older `test_rows_1298.py` probes now fail on 203 of 205 cases, for example `code/001/c1/1 is deferred, so it needs material, requirement, and decides`. They were written to pass on the code before a0b397f9, which added the judgment checks, so they no longer describe today's code. The new rows didn't cause this, since `needs_source` keeps them out of that run. They have done their job and shouldn't be read as a regression.

No result points at a defect other than the one its case names, so round 007 can start.
