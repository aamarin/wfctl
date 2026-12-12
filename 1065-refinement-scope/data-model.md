# Data model

The change adds no stored state. Two existing entities matter.

- **Review finding**: an entry in `plan-review.md` (ID `PR-nnn`) or `testing-review.md` (ID `TR-nnn`), with a priority of BLOCKER, MAJOR, or MINOR, a status of open or fixed, and the evidence it cites. Only the reviewer writes it. `/test-planning` reads it and never edits the report.
- **Named finding**: a finding whose ID the caller passes to `/test-planning`. It exists only in that one run's instructions, and isn't written anywhere.

Each caller names this set:

| Caller | Report | Named set |
| --- | --- | --- |
| `/plan-review` section 4 item 6 | `plan-review.md` | open BLOCKERs that cite `test-plan.md`, including those carried from a `TR` finding |
| `/plan-review` section 3 item 3, revise mode | `plan-review.md` | the one BLOCKER that cites both `plan.md` and `test-plan.md` |
| design passes step 4 or step 5, restarted session | `testing-review.md` | open BLOCKERs |
| design passes step 4 (first refinement, changed input) | `testing-review.md` | open BLOCKERs |
| design passes step 4 (after a person lifts the stop) | `testing-review.md` | open BLOCKERs, plus the person's answer |
| design passes step 5 | `testing-review.md` | open BLOCKERs |
| `/speckit.implement`, changed input | `testing-review.md` | open BLOCKERs |
