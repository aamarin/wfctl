| # | Action | Code | Changed |
|---|---|---|---|
| 1 | `Init` |  | `saidAns` = -1; `wantRefine` = FALSE; `restarts` = 0; `tpV` = 0; `saidDir` = -1; `directed` = -1; `personSaid` = FALSE; `code` = FALSE; `answered` = -1; `refinedSince` = FALSE; `assess` = [rev \|-> -1, blk \|-> FALSE, q \|-> FALSE, after \|-> FALSE] |
| 2 | `Reassess` |  | `assess` = rev \|-> 0, blk \|-> TRUE, q \|-> TRUE (changed keys) |
| 3 | `RefineOnce` |  | `tpV` = 1; `refinedSince` = TRUE |
| 4 | `Reassess` |  | `refinedSince` = FALSE; `assess` = rev \|-> 1, after \|-> TRUE (changed keys) |
| 5 | `RecordDirection` |  | `directed` = 1 |
| 6 | `LiftByDirection` ⚠ |  | `tpV` = 2; `directed` = -1; `refinedSince` = TRUE |