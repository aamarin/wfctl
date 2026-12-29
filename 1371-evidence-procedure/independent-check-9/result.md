# Result of the independent check of the corrected rules, 2026-12-29

The check passed. One new AI agent read the rules at `a15516be`, the assumptions, the first examples table, and #1371's five criteria, without the expected results. It got all 28 results and found no broken criterion. It used 58,854 tokens. The maintainer approved about 55,000.

It opened only its own file, and everything in that file was made up. Its start-up context mentioned the project and earlier checks, and it says that it set that aside. The agent that wrote the rules also wrote the examples and the expected results.

| Point | Class | What happens to it |
| --- | --- | --- |
| A colleague's reused idea isn't named beside an agent's | Loose reading of clear rules, fairly unlikely | #1438 follows the strict reading (finding 5 in the scan) |
| Nothing says to check who wrote a recorded reason | Loose reading of clear rules, and agent-written PR text is common | #1438 asks the developer (finding 5 in the scan) |
| A changed suggestion could count only for its reasoning | Harmless, since it only gives too little credit | Left as it is |
| The number of decisions isn't settled | Harmless | #1305 proposes three |
| What makes an explanation good enough | Speculative | Left as it is. The developer answers for their own decisions |
| No example for a decision that follows from another, a changed suggestion, or a source lost after counting | Optional | Left as it is |
| Saved guidance whose evidence becomes disputed or unreadable | Out of scope | #1461 |

The negative case wasn't repeated. In the eighth check, a reader who was told that a Git identity proves who decided got example 3 wrong, and the corrections didn't touch the sentence that was changed.
