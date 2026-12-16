# When corrections didn't converge: plan review on #1190

For #1183 (scope and convergence), #1079 (verification-guided design), and #1234 (skill comparison).

## What happened

| Round | BLOCKER | MAJOR | MINOR | Scope |
| --- | --- | --- | --- | --- |
| 1 | 3 | 15 | 4 | whole plan |
| 2 | 0 | 8 | 4 | whole plan |
| 3 | 1 | 6 | 4 | whole plan |
| 4, testing review only | 0 | 4 | 2 | the changed test method |
| 5, testing review only | 0 | 2 | 2 | round 4's corrections |

Rounds 2 and 3 each confirmed every fix and then found more histories that the hand-picked cases missed. Every finding was rated a local gap, so no single one suggested changing the approach. The pattern across rounds did.

## What changed

The maintainer approved changing how the tests are chosen instead of adding 11 more cases. The rule about which history matters is stated once instead of as a list of exceptions. Property tests check rules that must always hold, on generated review histories. The named failures stay as regression tests.

## What it showed

Demonstrated, by running the throwaway model in `property-model/`:

1. The five properties caught all 18 wrong implementations listed, including round 3's BLOCKER.
2. Writing the model found a state no review had named, before any code was written.
3. Round 4's reviewer wrote 15 more wrong implementations. The properties caught 10. Of the other 5, one is covered by a regression case and 4 became findings.
4. Round 4 also found three histories where the rules give a count that's too low. The generator couldn't produce them. The properties were right, and the generator's assumptions were the gap.

5. The corrected model passed at 400 histories per property and failed at 20,000 on one random seed out of four. It was a fourth history with a count that's too low. The accepted record already covered it, and the plan had dropped that rule once a baseline was set.
6. 25 of 27 wrong implementations fail a property at 400 histories. The other two need a fixed regression case, so the properties don't replace those cases.

7. A fifth review, limited to these changes, confirmed every earlier fix and found two more histories with a count that's too low (TR-037 and TR-038). The generator couldn't produce either one.
8. One rule then replaced the list of signs. It took fewer special cases in the model, and both new histories read unknown. All five properties pass at 20,000 histories on three seeds.

## The second reassessment

Property tests fixed how the tests were chosen, and the rule itself was still a list. It named each sign that a lost round took a link with it, and four corrections in a row added to that list. The reassessment asked what they had in common. Each one assumed that wfctl can tell a harmless lost round from a harmful one, and it can't, since only the lost file says what it held.

The maintainer approved one rule on 2026-12-15: any lost round makes every count in that plan unknown, and the agent reuses the maintainer's earlier answer while it applies. It costs an extra question when the lost round held no link. They also authorized no further testing review.

The fifth review used 194,524 tokens in 8m 13s.

Inferred: at least one of those three (TR-032) came from a rule added in round 2 to fix a MINOR finding.

Not shown: whether changing the method after round 2 would have saved round 3, or what it saved in tokens or time. There's no comparison run.

## What to take from it

1. Several rounds of local gaps in one rule are a sign to question how the rule is verified, even when every finding is small.
2. A property test is only as good as its generator. A reviewer's most useful question was which histories the generator can't produce.
3. Run the properties at a much larger size, on several seeds, before trusting the rules. The suite's normal size can miss a rare history.
4. Better tests don't fix a rule that's a list of exceptions. When each correction adds an entry, look for the one condition behind the entries.
5. A fix for a MINOR finding can add a rule that needs its own verification.
