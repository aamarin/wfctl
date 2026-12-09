| # | Action | Code | Changed |
|---|---|---|---|
| 1 | `Init` |  | `tpIn` = <<0, 0>>; `impl` = FALSE; `signedPlans` = <<>>; `signBy` = "none"; `tpV` = 0; `lastPS` = <<-1, -1, -1>>; `personSigned` = FALSE; `rep` = [has \|-> FALSE, plan \|-> 0, spec \|-> 0, tp \|-> 0, blk \|-> <<>>]; `signTriple` = <<-1, -1, -1>>; `planV` = 0; `act` = <<"init", "-", "-">>; `pAuth` = <<-1, -1, -1>>; `specV` = 0; `scanOK` = FALSE; `mem` = <<>>; `rounds` = 0 |
| 2 | `RunPlanReview("replay")` |  | `rep` = has \|-> TRUE, blk \|-> <<"plan">> (changed keys); `act` = <<"plan-review", "replay", "review">>; `scanOK` = TRUE; `rounds` = 1 |
| 3 | `SignOff("agent")` |  | `signedPlans` = <<0>>; `signBy` = "agent"; `signTriple` = <<0, 0, 0>>; `act` = <<"sign-off", "agent", "-">> |
| 4 | `Next` ⚠ |  | `impl` = TRUE; `act` = <<"implement", "pipeline", "start">> |