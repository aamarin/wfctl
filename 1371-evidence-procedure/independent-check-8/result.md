# Result of the independent check of the short rules, 2026-12-29

The check passed on the examples, and it found wording that could still credit the developer with something that isn't theirs. No rule has changed since `6bd16d4e`.

## How it ran

Two new AI agents each read one file: the rules and the first examples table, with the assumptions above it and without the expected results. The second agent's copy had one sentence of rule 2 changed, so that a Git identity proves who made a decision. Neither was told about the change or the other agent. Their tool logs show that each opened only its own file. Every example was made up. The agent that ran the check also wrote the rules and the expected results.

## Results

| Reader | Expected | What it gave |
| --- | --- | --- |
| 1, the real rules | The 20 expected results | All 20 match |
| 2, the wrong rule | "Counts" on example 3 | "Counts" on example 3. It also said that other sentences still make it Unknown |

The check can catch a wrong attribution. The second reader's other reading shows that the changed copy contradicted itself, so a repeat has to change those sentences too.

## Wording that could give the developer wrong credit

| | What the rules leave open | Found by |
| --- | --- | --- |
| W1 | Whether decisions that count only for their reasoning can add up to a preference for a solution someone else proposed | Reader 1, who called it the most serious |
| W2 | Whether a reason has to be from the time of the decision, or can be given during the scan | Both |
| W3 | What settles a conflict. Repeating the same answer seems enough to override a message that says an agent proposed it | Reader 1 |
| W4 | Whether a decision that goes against a candidate has to be the developer's own. A colleague's could look like a changed preference | Reader 1 |
| W5 | What a yes does when there are too few decisions for a candidate | Reader 1 |
| W6 | Whether one pre-AI decision is enough to drop the note about an agent's influence | Known limit 20 |
| W7 | Whether an agent's idea from an earlier project counts as the developer's when they use it again | The seventh check, S7 |

## Smaller points

1. A decision can be both AI-assisted and unknown. Both readers and CodeRabbit reported this. It changes only the label.
2. The rules don't say what happens to a suggestion the developer changed or rejected without a reason.
3. A rejected candidate could come back in other words.
4. When later decisions go the other way, the rules don't say whether they form a candidate of their own.
5. The rules leave the number of decisions to #1305.
6. "Listed" and "counts" are different things in rule 5, and the text doesn't say so.
7. The rules don't say when a suggestion becomes an instruction, whether a project rule the developer wrote counts, or whether a narrowed candidate is confirmed.
8. The examples say that a decision was "theirs", which could mean only that the developer approved it.
