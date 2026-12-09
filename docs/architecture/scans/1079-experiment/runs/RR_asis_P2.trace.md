| # | Action | Code | Changed |
|---|---|---|---|
| 1 | `Init` |  | `tpIn` = <<0, 0>>; `impl` = FALSE; `signedPlans` = <<>>; `signBy` = "none"; `tpV` = 0; `lastPS` = <<-1, -1, -1>>; `personSigned` = FALSE; `rep` = [has \|-> FALSE, plan \|-> 0, spec \|-> 0, tp \|-> 0, blk \|-> <<>>]; `signTriple` = <<-1, -1, -1>>; `planV` = 0; `act` = <<"init", "-", "-">>; `pAuth` = <<-1, -1, -1>>; `specV` = 0; `scanOK` = FALSE; `mem` = <<>>; `rounds` = 0 |
| 2 | `RunPlanReview("replay")` |  | `rep` = has \|-> TRUE (changed keys); `act` = <<"plan-review", "replay", "review">>; `rounds` = 1 |
| 3 | `PersonEdit("spec")` |  | `act` = <<"edit", "spec", "-">>; `specV` = 1 |
| 4 | `RunPlanReview("replay")` ⚠ |  | `tpIn` = <<0, 1>>; `tpV` = 1; `rep` = spec \|-> 1, tp \|-> 1 (changed keys); `act` = <<"plan-review", "replay", "review">>; `rounds` = 2 |