| # | Action | Code | Changed |
|---|---|---|---|
| 1 | `Init` |  | `saidAns` = -1; `wantRefine` = FALSE; `restarts` = 0; `tpV` = 0; `saidDir` = -1; `directed` = -1; `personSaid` = FALSE; `code` = FALSE; `answered` = -1; `refinedSince` = FALSE; `assess` = [rev \|-> -1, blk \|-> FALSE, q \|-> FALSE, after \|-> FALSE] |
| 2 | `Reassess` |  | `assess` = rev \|-> 0, blk \|-> TRUE (changed keys) |
| 3 | `RefineOnce` |  | `tpV` = 1; `refinedSince` = TRUE |
| 4 | `Reassess` |  | `refinedSince` = FALSE; `assess` = rev \|-> 1, q \|-> TRUE, after \|-> TRUE (changed keys) |
| 5 | `PersonAnswers` |  | `saidAns` = 1 |
| 6 | `RecordAnswer` |  | `saidAns` = -1; `answered` = 1 |
| 7 | `PersonSaysRefine` |  | `wantRefine` = TRUE; `saidDir` = 1; `personSaid` = TRUE |
| 8 | `RecordDirection` |  | `saidDir` = -1; `directed` = 1 |
| 9 | `LiftByAnswer` |  | `wantRefine` = FALSE; `tpV` = 2; `personSaid` = FALSE; `answered` = -1; `refinedSince` = TRUE |
| 10 | `Reassess` |  | `refinedSince` = FALSE; `assess` = rev \|-> 2, q \|-> FALSE (changed keys) |
| 11 | `LiftByDirection` ⚠ |  | `tpV` = 3; `directed` = -1; `refinedSince` = TRUE |