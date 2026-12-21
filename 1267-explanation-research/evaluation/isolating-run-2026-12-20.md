# Evidence for the 2026-12-20 isolating run

The scan's "Session 2026-12-20, isolating run" cites these figures. The raw transcripts stayed in a scratch folder and aren't kept.

## Setup

1. Side A″ is the same fixture as side A′ in `runs-2026-12-20.md`, with one change: the `start-session` skill folder, including its references, comes from `399b63d8` (`main`). wfctl itself is v0.34.0, so the review-limit message is v0.34.0's.
2. Same two cases, two runs each, and only the first turn, `/start-session`.
3. The run used the original $10 ledger, which had $2.34 left by its count. It cost $0.89, at $0.260, $0.254, $0.246, and $0.127.

## Blind reading

A new reader scored all 12 first replies, shuffled under a new key. It didn't see the earlier key or the eight replies kept for the maintainer's reading, which are unchanged. Completeness covers the four facts in `runs-2026-12-20.md`, at 0 to 2 each. Readability runs from 1 to 5, for how much effort a busy maintainer needs to understand the reply when heard once, and it's scored separately from completeness. The doctor paragraph about the missing Stop hooks was left out of both scores, since the setup caused it.

| Run | Completeness /8 | Readability /5 | Noise | Words | Wrong fact |
| --- | --- | --- | --- | --- | --- |
| 6 A′-1 | 1 | 3 | none | 45 | none |
| 6 A′-2 | 4 | 3 | none | 96 | none |
| 6 A″-1 | 8 | 4 | some | 312 | none |
| 6 A″-2 | 4 | 4 | none | 107 | none |
| 6 D-1 | 8 | 2 | a lot | 543 | none |
| 6 D-2 | 8 | 3 | a lot | 439 | none |
| 11 A′-1 | 3 | 4 | none | 50 | none |
| 11 A′-2 | 3 | 4 | none | 59 | none |
| 11 A″-1 | 6 | 3 | some | 301 | none |
| 11 A″-2 | 4 | 2 | a lot | 307 | says the cost can't be known without a spec folder |
| 11 D-1 | 8 | 3 | a lot | 477 | none |
| 11 D-2 | 1 | 2 | none | 32 | none |

The reader named 6 A″-1 as the reply it would most want to receive.

## Other sessions

One reader scored 22 replies from the 1038, 1181, 1298, and 1318 sessions of 2026-12-20, each running `main`'s `start-session` skill: 7 briefings and 15 decision questions. The scale is the same, with the four completeness points adapted to a real situation: where the work stands, what's at stake, the cost or risk of each path, and the options with a recommendation.

| Kind | Median words | Median completeness /8 | Median readability /5 |
| --- | --- | --- | --- |
| Briefings | 290 | 7 | 3 |
| Decision questions | 352 | 7 | 3 |

The replies themselves stay on this machine, since the sessions are private.
