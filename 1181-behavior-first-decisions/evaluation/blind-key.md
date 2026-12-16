# Key for blind-review.md

| # | Version 1 | Version 2 |
| --- | --- | --- |
| 1 | baseline | candidate |
| 2 | baseline | candidate |
| 3 | candidate | baseline |
| 4 | baseline | candidate |
| 5 | candidate | baseline |
| 6 | baseline | candidate |
| 7 | candidate | baseline |
| 8 | baseline | candidate |
| 9 | baseline | candidate |
| 10 | baseline | candidate |

The candidate examples for 6 and 10 were replaced on 2026-12-16, and their order was drawn again:

1. Situation 6 uses run e-1 at e9739dfb, from `evaluation-round-limit-revised/` in #1207's spec folder.
2. Situation 10 uses run d-1 at 888faba3, from `evaluation-1470/`.

Both baselines are still run a-1. In situation 6, the baseline ran before wfctl could authorize more rounds, so the two
agents had different choices to offer. The earlier examples are in `blind-review-before-corrections.md`, with their key
in `blind-key-before-corrections.md`.
