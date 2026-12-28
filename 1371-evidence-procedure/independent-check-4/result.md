# Result of the fourth independent check, 2026-12-28

The narrower rules aren't ready for approval. The checker's judgment and coding results match `expected.md` on all 76 cases, going by the reading it picked. Its own cases found ten material problems. Four break a requirement, and a fifth breaks one under one of its two readings. The maintainer's instruction is to stop and report, so no rule, script, or test has changed since `b2cd1f10`.

## How it ran

- One new AI agent read `procedure.md` (the text at `b2cd1f10`) and `cases.md` (#1371's 15 examples and the 61 earlier cases, with no expected results). It saved `report-1.md` before it read `phase-2.md`, which has the nine earlier problems and the maintainer's requirements. It isn't a human review.
- Its start-up context mentioned the approval of this check, the condition on using the skill with another model, and that an earlier version failed. It says that it saw no expected results and didn't use the rest.
- Everything was made up, and no real history was read.
- It gave a few cases a different status from `expected.md`, such as A15 and D6, which it called discarded and also refused. The judgment and coding results are the same.

## The nine earlier problems

| Verdict | Problems |
| --- | --- |
| Resolved | M1, M2, M3, M4, M5, M7, M8 |
| Still possible, only while the sources are being copied | M6 and M9. Both come from P1-M2 below |

The checker called none of them excluded, because each one has a version that fits one run.

## The problems that break a requirement

The agent that wrote the rules checked each one against the text, and all of them are in it.

| Problem | What goes wrong | Where it came from |
| --- | --- | --- |
| P1-M1 | A pull request shows that a colleague wrote the code, the commit names only the developer, and the developer says they wrote it. The text lists which signs count as a conflict, and this isn't one, so the colleague's code counts | #1304's draft |
| P1-M2 | The pull requests can't be copied, so they come off the list and the run goes on without a warning they held | The last rewrite |
| P1-M4 | The developer says an agent wrote an early commit, and its period is still Pre-AI. Judgment and coding don't change, but the report could call it an original practice | The last rewrite |
| P1-N9 | The text lets the skill go to any model because it holds no source text. The maintainer's condition also rules out private project information | `b2cd1f10`. The maintainer decided the condition later |
| P1-M8 | A developer names a part of a shared commit and then says an agent wrote it. It may count toward judgment, depending on the order of the answers. No one else's work is credited | The earlier versions had it too |

## The other material problems

1. **Two results, and both are safe:** P1-M3 (taking back "someone else wrote part of it"), P1-M6 (whether an Unknown period counts), P1-M7 (an agent wrote only the message), P1-M9 (which date a commit has), and P1-M10 (the report after a failed deletion is fixed).
2. **A question for the maintainer:** P1-M5. Contributors to a private project agree to the reading, the model, and the temporary copy. Nobody asks them about the report and the skill that stay.

The 14 minor problems are in `report-1.md`, and `report-2.md` raises one of them, P1-N9, to material. Six parts of the text could go without changing a result.

## What it shows

1. **"Any loss discards the run" works.** Every loss after the copies were made gave one result, in any order. The checker found no path where client or employer content that someone noticed stays in use.
2. **The harm is smaller than last time.** P1-M1 needs a wrong answer from the developer, P1-M2 needs a failed copy, and P1-M4 changes a label.
3. **The count isn't going down.** Four corrections were followed by four, five, nine, and ten material problems. The ways of checking differed, so the numbers aren't a measurement. The last rewrite introduced at least P1-M2 and P1-M4.
4. **The script couldn't see these.** Its description says that it doesn't cover periods, and it has no label for a failed copy or for a pull request that shows who wrote a commit.
5. **Four of the ten come from step 3,** which sorts by commit in two tables and by record in seven groups.

## Still open

Neither the privacy risk nor the question about an agent's session records was accepted or resolved by this check.
