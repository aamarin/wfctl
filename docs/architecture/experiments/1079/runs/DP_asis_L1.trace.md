| # | Action | Code | Changed |
|---|---|---|---|
| 1 | `Init` |  | `saidAns` = -1; `wantRefine` = FALSE; `restarts` = 0; `tpV` = 0; `saidDir` = -1; `directed` = -1; `personSaid` = FALSE; `code` = FALSE; `answered` = -1; `refinedSince` = FALSE; `assess` = [rev \|-> -1, blk \|-> FALSE, q \|-> FALSE, after \|-> FALSE] |
| 2 | `Reassess` |  | `assess` = rev \|-> 0, blk \|-> TRUE (changed keys) |
| 3 | `RefineOnce` |  | `tpV` = 1; `refinedSince` = TRUE |
| 4 | `Reassess` |  | `refinedSince` = FALSE; `assess` = rev \|-> 1, after \|-> TRUE (changed keys) |
| 5 | `Restart` |  | `restarts` = 1 |
| 6 | `PersonSaysRefine` |  | `wantRefine` = TRUE; `saidDir` = 1; `personSaid` = TRUE |
| 6 | `PersonSaysRefine` ⚠ |  | (stutter) |