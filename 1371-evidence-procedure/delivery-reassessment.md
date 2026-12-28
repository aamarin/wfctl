# Whole-delivery reassessment of #1371, 2026-12-28

The remaining problems come from both the design and unnecessary scope. The rules try to save part of the evidence after some of it is lost, and four of the issue's 15 examples were written to expect that. We recommend a smaller set of rules instead of the approved rewrite. It gives a different result on two of the 15 examples, so the maintainer decides.

No rule, script, or criterion has changed since `bb150d7d`.

## The objective, apart from the current rules

#1305 needs a first private report on how one developer works. It has one authorized list of sources, at most 15 candidates, and about three hours of the developer's time. The developer confirms every choice before it counts. #1305 allows a result with no rules at all, as long as it's honest.

The minimum that serves this is:

1. Nothing is read, sent to a model, or kept without permission.
2. Nobody else's work is credited to the developer.
3. Every claim rests on evidence that's still there and still allowed.
4. The developer confirms what counts.

Saving every usable piece of evidence isn't on that list.

## Where the scenarios came from

| Cases | Count | Origin | What they are |
| --- | ---: | --- | --- |
| A1 to A15 | 15 | The issue's accepted examples, written from the problems #1304's reviews found | Required, until the maintainer changes one |
| B1 to B12 | 12 | The agent that wrote the corrections | Mostly optional. They cover what's left after a loss |
| C1 to C15 | 15 | #1304's results table and its earlier defects | Required behavior that already worked |
| D1 to D9 | 9 | The first independent check | Mixed. D3 and D9 are realistic privacy risks |
| E1 to E10 | 10 | The second independent check | Mixed. E1 (a crash) and E2 (a description in another change) are realistic privacy risks |

## What the complexity comes from

| Source of defects | Evidence lost, or private content found | Everything else |
| --- | ---: | ---: |
| #1304's 25 material defects | 11 (1, 7, 9, 11, 14, 17, 18, 20, 22, 23, 25) | 14 |
| First check of #1371 | 2 of 4 | 2, both shared authorship |
| Second check of #1371 | 4 of 5 | 1, shared authorship |

This is the agent's own sorting, and nobody else has checked it.

- **From the design:** the rules keep a choice alive after part of its evidence is lost. That needs separate handling for support, limits, excerpts, remembered answers, and held-back items, and the defects sit where those meet.
- **From the scope:** examples 3a, 3b, 4b, and 6 expect a choice to count after a loss. Their goal is to keep more evidence, which #1305 doesn't need.
- **From the problem itself:** a model can't unsee what it has read, and a program can't recognize a private description that nothing marks. No set of rules removes this.

## The smaller rules

1. A source is read only if the developer says everything in it is theirs to share, or every owner has allowed it. An employer's source still needs approval for each run. A source that mixes in someone else's private content is left out as a whole.
2. If someone else's private content turns up anyway, the run stops. Everything the method took from that source is deleted, including what an earlier run stored, and the source is off the list until the developer lists it again.
3. A commit counts in full only if the developer is its only human author. Otherwise, only the part they name counts. A commit that doesn't name them counts for nothing.
4. If permission is lost for anything a choice was judged from, the choice is dropped and stays dropped. If a source has only expired or gone missing, a stored excerpt can still stand in for what it shows. Without one, a lost sign of an agent drops the choice.
5. Cleanup after a crash follows the exception the maintainer already approved.

## What the test showed

We ran a throwaway model of these rules on the same made-up labels as the committed tests.

| Check | Smaller rules |
| --- | --- |
| The issue's 15 examples | 13 give the agreed counts. 4b and 6 give No instead of Yes for judgment |
| The other 22 examples in the tests | 18 the same. Four lose evidence |
| #1304's results table | 18 of 18 the same |
| The issue's five statements, over 511,488 combinations, with and without a private part in the repository | All hold. With one, nothing from that repository counts |
| Cases that count here and not under the current rules | None |

Every difference loses evidence, and none adds a false credit. When we treated lost permission as an expired source, two of the five statements broke, so the check can fail.

An even stricter version, which drops a choice after any loss, also changes 3a and 3b. We don't recommend it because transcripts expire on their own.

Limits: the agent that wrote the current rules also wrote this model. It checks labels, not wording, and earlier scripts passed on text that had material defects. It checks counts only. The rules still need written text and an independent check.

## What the two changed examples cost

- **4b.** An agent wrote the commit, the developer remembers that, and permission for the transcript is withdrawn. The choice no longer counts toward judgment.
- **6.** The code is in someone else's private module, and the developer's own commit message gives nothing away. The message no longer counts.

This changes the results in examples 4b and 6, which the fourth and fifth criteria cite. It also narrows the maintainer's instruction to "preserve independently safe evidence", since a mixed source is left out as a whole.

## Would we choose the same approach today?

No. The known defects show that partial recovery is where the rules keep failing, and the first run doesn't need it. If #1305 ends up with too little evidence, recovery can be added for the case that turned out to matter.

## What stays open under either design

A model could still see private content that nothing marks, in a source the developer listed as entirely theirs. Leaving out mixed sources makes that less likely, and doesn't remove it. The maintainer still has to accept or reject that risk.
