| # | Action | Code | Changed |
|---|---|---|---|
| 1 | `Init` |  | `tpIn` = <<0, 0>>; `impl` = FALSE; `signedPlans` = <<>>; `signBy` = "none"; `tpV` = 0; `lastPS` = <<-1, -1, -1>>; `personSigned` = FALSE; `rep` = [has \|-> FALSE, plan \|-> 0, spec \|-> 0, tp \|-> 0, blk \|-> <<>>]; `signTriple` = <<-1, -1, -1>>; `planV` = 0; `act` = <<"init", "-", "-">>; `pAuth` = <<-1, -1, -1>>; `specV` = 0; `scanOK` = FALSE; `mem` = <<>>; `rounds` = 0 |
| 2 | `RunPlanReview("replay")` |  | `rep` = has \|-> TRUE (changed keys); `act` = <<"plan-review", "replay", "review">>; `rounds` = 1 |
| 3 | `SignOff("person")` |  | `signedPlans` = <<0>>; `signBy` = "person"; `lastPS` = <<0, 0, 0>>; `personSigned` = TRUE; `signTriple` = <<0, 0, 0>>; `act` = <<"sign-off", "person", "-">>; `pAuth` = <<0, 0, 0>> |
| 4 | `RunPlanReview("replay")` |  | `act` = <<"plan-review", "replay", "scan">>; `scanOK` = TRUE |
| 5 | `RunPlanReview("replay")` |  | `rep` = blk \|-> <<"plan">> (changed keys); `signTriple` = <<-1, -1, -1>>; `act` = <<"plan-review", "replay", "review">>; `pAuth` = <<-1, -1, -1>>; `rounds` = 2 |
| 6 | `Next` ⚠ |  | `impl` = TRUE; `act` = <<"implement", "pipeline", "start">> |